# MERUPAKAN PROJRECT KARTU ISOTOP
import math

nama_isotop = input("Masukan Nama isotop (Cukuo simbolnya saja) :").strip().capitalize()
nomor_massa = int(input("Masukan Nomor massa isotop : "))
waktu_paruh = float(input("Masukan waktu paruh isotop : "))
satuan_waktu = input("Masukan satuan waktu waktu paruh : ").strip()

konstanta_peluruhan = math.log(2) / waktu_paruh


print(
    f"{nama_isotop}-{nomor_massa} | A = {nomor_massa} | T1/2 = {waktu_paruh} {satuan_waktu}"
)
print(f"konstanta peluruhan = {konstanta_peluruhan:.5f} /{satuan_waktu}")
