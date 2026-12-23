import datetime as dt

import P14_input_aman as p14
import zfmodul as zf

# ISotop Dictionary, Data dari IAEA LIVECHART

isotop_dict = {
    "C-14": (5700, "tahun"),
    "Co-60": (5.27, "tahun"),
    "I-131": (8.0252, "hari"),
    "Cs-137": (30, "tahun"),
    "Th-232": (1.4 * 10**10, "tahun"),
    "U-235": (7.04 * 10**8, "tahun"),
    "U-233": (1.5919 * 10**5, "tahun"),
    "U-238": (4.468 * 10**9, "tahun"),
    "Am-241": (432.6, "tahun"),
    "Pu-239": (24110, "tahun"),
}

""" Dictionary untuk Konversi Satuan """
konv_ke_hari = {
    "tahun": 365.25,
    "bulan": 30.4375,
    "minggu": 7,
    "hari": 1,
    "jam": 1 / 24,
    "menit": 1 / 1440,
}


""" Fungsi konversi satuan waktu, Asumsi 1 tahun 365.25 hari """


def konversi_satuan_waktu(nilai, dari, ke):
    dalam_hari = nilai * konv_ke_hari[dari]  # SATUAN AWAL
    hasil = dalam_hari / konv_ke_hari[ke]
    return hasil


""" Minta satuan untuk perhitungan aktivitas tersisa """


def minta_satuan():
    while True:
        satuan_t = (
            input("Masukan satuan t (tahun/bulan/minggu/hari/jam/menit) : ")
            .strip()
            .lower()
        )
        if satuan_t in konv_ke_hari:
            return satuan_t
        print("satuan tidak dikenali!")


""" FUNGSI UNTUK PENCATATAN DAN PENAMBAHAN """

# Menu lihat RIwayat

def catat_riwayat(isotop, a0, t, satuan, hasil) :
    waktu = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    baris = f"{waktu} | {isotop} | A0 = {a0} | t={t} {satuan} | A={hasil:.5e}"
    with open("riwayat.txt", "a", encoding="utf-8") as f :
        f.write(f"{baris}")


#MENAMPILKAN RIWAYAT
def tampilkan_riwayat():
    try : 
        with open("riwayat.txt", "r", encoding="utf-8") as f :
            for nomor, baris in enumerate(f,start=1) :
                print(f"{nomor}. {baris.strip()}")
    except FileNotFoundError: 
        print("Belum ada riwayat")


#MINTA ISOTOP

def pengisian_isotop():
    isotop = minta_isotop()
    waktu_paruh, satuan = isotop_dict[isotop]
    return isotop, waktu_paruh, satuan


""" ============= MENU UTAMA ============== """
""" Tampilkan menu """


def tampilkan_menu():
    print("========== Radiactive Decay CLI ===========")
    print(""" 1. Lihat daftar isotop
            \n 2. Hitung Konstanta Peluruhan (lamda)
            \n 3. Hitung aktivitas Tersisa A(t)
            \n 4. Hitung Waktu untuk mencapai suatu fraksi
            \n 5. Lihat Riwayat
            \n 6. Keluar    """)


""" MENU 1 : Function lihat daftar isotop"""


def lihat_daftar_isotop():
    nama_isotop = "Nama Isotop"
    waktu_peluruhan = "Waktu Paruh"
    print(f"{nama_isotop:>10}, {waktu_peluruhan:>28}")
    for a, b in isotop_dict.items():
        print(f"{a:>10} {b[0]:>23.2e} {b[1]} ")


""" MINTA ISOTOP : Function Hitung Konstanta Peluruhan """


def minta_isotop():
    while True:
        input_isotop = (
            input("Masukan Isotop (contoh: isotop-231) : ").strip().capitalize()
        )
        if input_isotop in isotop_dict:
            return input_isotop
        print("Isotop tidak ditemukan!")


""" MENU 2 : Function Menghitung Konstanta Peluruhan """


def menu_lambda():
    isotop, waktu_paruh, satuan = pengisian_isotop()
    lam = zf.konstanta_peluruhan(waktu_paruh)
    print(f"λ [{isotop}] = {lam:.5e} /{satuan}")


""" MENU 3 : Function Aktivitas Tersisa"""


def menu_aktivitas():
    isotop, waktu_paruh, satuan = pengisian_isotop()
    a0 = p14.minta_angka("Masukan Aktivitas Awal isotop : ")
    t = p14.minta_angka("Masukan nilai t : ")
    satuan_t = minta_satuan()
    t_konversi = konversi_satuan_waktu(t, satuan_t, satuan)
    aktivitas = zf.aktivitas_tersisa(a0, waktu_paruh, t_konversi)
    print(f"Aktivitas {isotop} pada {t} {satuan_t} adalah {aktivitas:.5e}")
    catat_riwayat(isotop,a0, t, satuan_t, aktivitas)


""" MENU 4 : Function Suatu fraksi """


def menu_waktu_fraksi():
    isotop, waktu_paruh, satuan = pengisian_isotop()
    while True:
        inp_fraksi = p14.minta_angka("Masukan fraksi 0 < x < 1 : ")
        if inp_fraksi > 0 and inp_fraksi < 1:
            break
        print("Fraksi Harus antara 0 dan 1 !")
    waktu = zf.waktu_mencapai_fraksi(waktu_paruh, inp_fraksi)
    print(f"untuk {isotop} mencapai {inp_fraksi} adalah {waktu:.5e} {satuan}")



# MULAI
def main():
    while True:
        tampilkan_menu()
        teks = input("Silahkan Pilih Angka Pada Menu untuk melanjutkan : ").strip()
        # Menu 1
        if teks == "1":
            lihat_daftar_isotop()
        elif teks == "2":
            menu_lambda()
        elif teks == "3":
            menu_aktivitas()
        elif teks == "4":
            menu_waktu_fraksi()
        elif teks == "5": 
            tampilkan_riwayat()
        elif teks == "6" :
            print("TERIMA KASIH!")
            break
        else:
            print("Masukan Pilihan Menu yang Valid!")


if __name__ == "__main__":
    main()