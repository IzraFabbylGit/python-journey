# DEBUGGING LAB 1
# Tujuan program: mencetak rata-rata dosis harian seorang pekerja radiasi.
# Hasil yang seharusnya: Rata-rata dosis: 0.108 mSv

dosis_harian = [0.12, 0.08, 0.15, 0.10, 0.09]  # mSv per hari

total = 0
for d in dosis_harian:
    total += d

rata_rata = total / len(dosis_harian)
print(f"Rata-rata dosis: {rata_rata:.3f} mSv")

# LIST PERBAIKAN
"""
    1. PADA LIST TERDAPAT KESALAHAN DATA TYPE YAITU STR,Sehingga tidak bisa di lakukan penjumlahan 
    pada loop
    2. Ditemukan menggunakan F5 debugger, menunjukan adanya kesalahan pada data type di list
    dosis_harian 
"""
# DEBUGGING LAB 2
# Tujuan program: tabel inti tersisa N(t) = N0 * (1/2)^(t / T_half)
# Hasil yang seharusnya:
#   t = 0  -> 1000.0
#   t = 5  -> 500.0
#   t = 10 -> 250.0
#   t = 15 -> 125.0

N0 = 1000
T_half = 5  # tahun

for t in range(0, 20, 5):
    N = N0 * ((1 / 2) ** (t / T_half))
    print(f"t = {t:<2} -> {N}")


""" ===== LIST PERBAIKAN =====
    1. Kesalahan pada penulisan rumus N, Tidak adanya tanda kurung pada 1/2 dan juga t/T_half
    2. Ditemukan setelah meruning codenya, terlihat bahwa hasilnya berbeda dengan hasil yang seharusnya. 
"""
# DEBUGGING LAB 3
# Tujuan program: mengembalikan cacah terbesar dari sebuah list.
# Hasil yang seharusnya: 90


def cari_maks(data):
    maks = data[0]
    for x in data:
        maks = max(maks, x)
    return maks


cacah = [48, 90, 52, 60, 70]
print(cari_maks(cacah))


""" 
    1. Kesalahnnya adalah pada identation di return- nya. identationnya kelebihan satu (1)
    tab lagi. sejajar dengan for, setelah semuanya berhasil di running, dan awalnya malah sejajar dengan for 
    2. Ketahuan dari uji coba pada nilai list di cacahya, ternyata selalu balik ke nilai awal, index 0
"""
