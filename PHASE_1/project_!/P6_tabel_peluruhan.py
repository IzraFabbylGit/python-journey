# membuat tabel dari peluruhan radioaktif suatu zat radioaktif

jumlah_awal_N0 = 1000
waktu_paruh = 15
step = 5
waktu_maksimum = 50

print("--------------- TABEL PELURUHAN --------------")

print(f"{'t (tahun)':>10} {'n_t':>12}")

for t in range(0, waktu_maksimum + 1, step):
    n_t = jumlah_awal_N0 * (1 / 2 ** (t / waktu_paruh))
    print(f"{t:>10} {n_t:>12.2f}")
