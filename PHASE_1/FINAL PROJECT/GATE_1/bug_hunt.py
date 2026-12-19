"""
BAGIAN C - BUG HUNT (15 menit)
Tiga fungsi di bawah ini PUNYA SATU BUG masing-masing.
Tugasmu, untuk tiap fungsi:
  1. Tulis nomor baris yang salah
  2. Jelaskan 1-2 kalimat: kenapa salah, dan apa dampaknya
  3. Tulis perbaikannya
JANGAN langsung mengedit lalu menebak. Jalankan file ini, lihat output-nya,
dan gunakan debugger / print kalau perlu.
"""


def rata_rata(data):
    """Mengembalikan rata-rata dari list angka."""
    for x in data:
        total = 0
        total += x
    return total / len(data)


"""  FUNGSI PERTAMA 
Fungsi: rata_rata("data")
Baris: 16, total = 0 
Penyebab: total = berada pada dalam loop foor, seharusnya variable total = 0 berada sebelum loop fo-rnya. 
Perbaikan: 

def rata_rata_rev(data):
    total = 0
    for x in data:
        total += x
    return total / len(data)
"""


def batas_dosis(kategori):
    """Pekerja radiasi: 20 mSv/tahun. Magang: 6. Masyarakat umum: 1."""
    if kategori == "pekerja" or "magang":
        return 20
    elif kategori == "umum":
        return 1
    return None


"""  FUNGSI KEDUA
Fungsi: BATAS_DOSIS(kategori)
Baris: 36 dst, or "magang" 
Penyebab:   terjadi kesalahan pada if pertama, kemudian return untuk "magang" 
            seharusnya kan nilainya 6 dan itu blum ada, sehingga seharusnya ada elif lagi
            kemudian, membandingkan dengan or pada string maka nilainya pada kedua string akan TRUE maka 
            ini tidak benar, sehingga perlu dibuat elif baru untuk itu dan return nilainya "magangm yaitu 6  

Perbaikan: 
def batas_dosis(kategori):
    if kategori == "pekerja":
        return 20
    elif kategori == "umum":
        return 1
    elif kategori == "magang":
        return 6 
    else :
        "None"
"""


def urut_tanpa_ubah(data):
    """Mengembalikan list terurut. List ASLI tidak boleh berubah."""
    salin = data
    salin.sort()
    return salin


if __name__ == "__main__":
    print("rata_rata([2, 4, 6])        ->", rata_rata([2, 4, 6]), "(harusnya 4.0)")
    print("batas_dosis('magang')       ->", batas_dosis("magang"), "(harusnya 6)")
    print("batas_dosis('umum')         ->", batas_dosis("umum"), "(harusnya 1)")
    asli = [3, 1, 2]
    hasil = urut_tanpa_ubah(asli)
    print(
        "urut_tanpa_ubah([3, 1, 2])  ->",
        hasil,
        "| list asli sekarang:",
        asli,
        "(asli harusnya tetap [3, 1, 2])",
    )


"""  FUNGSI KETIGA
Fungsi: urut tanpa ubah (kategori)
Baris: 66 dna 67 
Penyebab:   Bug-nya ada di baris salin = data, karena bagian itu hanya menyalin ulang si data dan baris bawahnya (salin.sort()) tidak di store ke variabel dan bersifat lokal. 
            Dampaknya,  data diluar fungsi ikut berubah. Perbaikannya sorted(data) benar karena membuat list baru di dalam fungsi.
Perbaikan: 
def urut_tanpa_ubah(data):
    salin = sorted(data)
    return salin
"""
