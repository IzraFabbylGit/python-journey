# Membuat buku untuk isotop dengan satuannya
# Menggunakan dictionary dan tuple
# Sumber menggunakan data dari IAEA Livechart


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

# print(isotop_dict["U-233"])
# print("U-233" in isotop_dict) #ini ngecek ada ga di dictionary
# isotop_dict["C-12"] = ["stable"] # Cara menambahkan ke dalam dictionary
# del isotop_dict["C-12"]
## print(isotop_dict) #Menampilkan keselurhan isi dictionary

# Loop Menu 1

while True:
    print("===== Buku Isotop =====")
    print("1. Cari, 2. Tampilkan, 3. Tambah, 4. Hapus, 5. Keluar")
    pilih_menu = input("Silahkan pilih menu(masukan angka-nya saja): ").strip()

    if pilih_menu == "1":
        Masukan_data = (
            input("Masukan Isotop yang ingin anda cari dengan format contoh O-16 : ")
            .strip()
            .capitalize()
        )
        if Masukan_data in isotop_dict:
            data = isotop_dict[Masukan_data]
            print(f"{Masukan_data} = Waktu paruh-nya adalah {data}")
        else:
            print("Data tidak ditemukan!")
    elif pilih_menu == "2":
        nama_isotop = "Nama Isotop"
        Waktu_satuan = "Waktu Paruh"
        print(f"{nama_isotop:>12} {Waktu_satuan:>28}")
        for isotop, data in isotop_dict.items():
            print(f"{isotop:>12} {data[0]:>23.2e} {data[1]}")
    elif pilih_menu == "3":
        isotop_baru = (
            input(
                "Masukan isotop baru dengan format 'lambangisotop + '-' + nomor massa : "
            )
            .strip()
            .capitalize()
        )
        waktu_paruh_baru = input("masukan waktu paruh : ")
        satuan_baru = input("Masukan satuan waktu paruhnya : ").strip().capitalize()
        if not isotop_baru in isotop_dict:
            print("Merupakan Data Baru!")
            isotop_dict[isotop_baru] = (float(waktu_paruh_baru), satuan_baru)
        else:
            print("Data sudah ada di library!")
        print(isotop_dict)
    elif pilih_menu == "4":
        hapus_isotop = (
            input("Masukan isotop yang mau dihapus dari library : ")
            .strip()
            .capitalize()
        )
        if hapus_isotop in isotop_dict:
            print("Isotop ada dalam daftar, isotop akan dihapus!")
            isotop_dict.pop(hapus_isotop)
        else:
            print("Isotop tidak ada di dalam daftar, coba lagi!")
        print(isotop_dict)
    elif pilih_menu == "5":
        print("Terima Kasih!")
        break
    else:
        print("Masukan Pilihan yang Valid !")
