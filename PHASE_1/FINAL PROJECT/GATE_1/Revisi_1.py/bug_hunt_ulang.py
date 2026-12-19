"""
BAGIAN C (ULANG) - BUG HUNT (15 menit)
Tiga fungsi di bawah ini PUNYA SATU BUG masing-masing.
Untuk tiap fungsi, tulis:
  1. Nomor baris yang salah
  2. Penyebab: kenapa salah dan apa dampaknya (1-2 kalimat, kata-katamu sendiri)
  3. Perbaikan (kode)
Jalankan file ini dulu dan baca outputnya. Gunakan debugger atau print kalau perlu.
"""


def faktorial(n):
    """Mengembalikan n! (faktorial), n >= 0. Contoh: faktorial(5) = 120, faktorial(0) = 1."""
    hasil = 0
    for i in range(1, n + 1):
        hasil = hasil * i
    return hasil


"""Baris 14
ALASAN :    pada baris 14, hasil seharusnya mulai dari 1, karena faktorial adalah hasil kali, sehingga kalau hasil 
            mulai dari 0 maka hasilnya tetap kembali ke 0 (matematika dasar semua dikali 0 maka hasilnya 0).


Perbaikan : 
def faktorial(n):
    Mengembalikan n! (faktorial), n >= 0. Contoh: faktorial(5) = 120, faktorial(0) = 1.
    hasil = 1
    for i in range(1, n + 1):
        hasil *= i
    return hasil
"""


def bersihkan_nama(nama):
    """Menghapus spasi di awal/akhir dan mengubah ke huruf kecil. ' Cs-137 ' -> 'cs-137'."""
    nama.strip()
    nama.lower()
    return nama


"""BARIS ; 39-40, 
ALASAN :    KARENA baris tersebut tidak sdi strore ke satu variabel, dan tujuannya adalah 
            ingin membuat nama tersebut menghilangkan spasi dan sekaligus lower. KEMUDIAN, STRIP() DAN LOWER() ITU 
            MENGEMBALIKAN STRING YANG BARU DAN STIRNG BERSIFAT IMUTABLE, JADI HASILNYA HARUS DI TANGKAP 
            ATAU DI MASUKAN KE VARIABEL BARU. 
PERBAIKAN :
def bersihkan_nama(nama):
    nama = nama.strip().lower()
    return nama
"""


def status_dosis(dosis):
    """dosis < 1: 'aman', 1 sampai < 20: 'waspada', 20 ke atas: 'bahaya'."""
    if dosis >= 1:
        return "waspada"
    elif dosis >= 20:
        return "bahaya"
    return "aman"


""" Perbaikan 
baris : 55-59
ALASAN :    Tidak semua kriteria terpenuhi, ada keriteria yang salah, ada batas tepi yang membuat eror seperti nilai -122313,
            kemudian untuk keriteia aman nuya belum ada syarat elif nya. 
Perbaikan : 
def status_dosis(dosis):
    dosis < 1: 'aman', 1 sampai < 20: 'waspada', 20 ke atas: 'bahaya'
    if dosis >= 0 and dosis < 1:
        return "aman"
    elif dosis >= 1 and dosis < 20:
        return "waspada"
    elif dosis >= 20 :
        return "bahaya"
    else : 
        return "INVALID"
"""

if __name__ == "__main__":
    print("faktorial(5)            ->", faktorial(5), "(harusnya 120)")
    print(
        "bersihkan_nama(' Cs-137 ') ->",
        repr(bersihkan_nama(" Cs-137 ")),
        "(harusnya 'cs-137')",
    )
    print("status_dosis(0.5)       ->", status_dosis(0.5), "(harusnya 'aman')")
    print("status_dosis(5)         ->", status_dosis(5), "(harusnya 'waspada')")
    print("status_dosis(25)        ->", status_dosis(25), "(harusnya 'bahaya')")
