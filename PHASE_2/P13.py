# TUJUAN : Program menu interaktif

"""Punya beberapa menu yaitu
1. Lihat dagatar isotop
2. Hitung Konstanta Peluruhan (/lamda)
3. Hitung Aktivitas Tersisa A(t)
4. Hitung Wkaktu Untuk mencapai Fraksi Tertentu
5. Keluar
"""

# SPESIFIKASI
""" 1. Data >= 8 isotop dari P9 (nama -> waktu paruh+satuan)
    2. Konversi satuan waktu tahun/bulan/hari lewat fungsi 
    3. Fungsi perhitungan dari P11 import atau disalin sebagai modul
    4. Validai terbagi beberapa : 
        a. input negatif
        b. input teks (string)
        c. isotop tidak ada
        d. fraksi diluar 0,1 = fraksi antara 0,.... sampai 1
    5. menu berulang dan "update" sampai pengguna memilih keluar
"""

# Konsep gabungan
""" 1. Menggunakan while + menu, 
    2. dictionary
    3. fungsi
    4. validasi input
    5. f-string, 
    6. if/elif/else
"""

# Selesai Bila (Target)
"""========= TARGET =========
    1. >= 150 baris, >= 8 fungsi, tidak ada kode duplikat
    2. tidak crash untuk 10 input salah (kalau salah continue loop nya!)
    3. README singkat di repo
    4. Menjelaskan alur program dari menu hasil dalam 3 menit tanpa melihat kode
"""

# IMPORT MODULE PART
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


""" FUNGSI MINTA ANGKA """


def minta_angka(pesan):
    while True:
        teks = input(pesan).strip()
        try:
            angka = float(teks)
        except ValueError:
            print("Bukan angka !")          
            continue
        if not math.isfinite(angka) :                    # angka tidak terbatas (nan/inf)
            print("Angka tidak terbatas nan /inf")
            continue
        if angka < 0 :                    
            print("Angka bernilai negatif, Harus Positif")
            continue
        return angka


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
            \n 5. Keluar """)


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
    a0 = minta_angka("Masukan Aktivitas Awal isotop : ")
    t = minta_angka("Masukan nilai t : ")
    satuan_t = minta_satuan()
    t_konversi = konversi_satuan_waktu(t, satuan_t, satuan)
    aktivitas = zf.aktivitas_tersisa(a0, waktu_paruh, t_konversi)
    print(f"Aktivitas {isotop} pada {t} {satuan_t} adalah {aktivitas:.5e}")


""" MENU 4 : Function Suatu fraksi """


def menu_waktu_fraksi():
    isotop, waktu_paruh, satuan = pengisian_isotop()
    while True:
        inp_fraksi = minta_angka("Masukan fraksi 0 < x < 1 : ")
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
            print("TERIMA KASIH!")
            break
        else:
            print("Masukan Pilihan Menu yang Valid!")


if __name__ == "__main__":
    main()
