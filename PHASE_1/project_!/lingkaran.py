import math as mh

phi = mh.pi

# Rumus luas lingkaran
r = float(input("MASUKAN NILAI JARI-JARI LINGKARAN : "))

A = phi * r**2

print(f"Luas lingkaran dengan jari-jari {r} adalah : {A:.3e}")
print(f"Luas lingkaran dengan jari-jari {r} adalah : {A:.3g}")

# Keliling lingkarna

K = 2 * phi * r
print(f"Luas lingkaran dengan jari-jari {r} adalah : {K:.3f}")


"""Note 
    penggunaan .3f menandakan "f"= desimal biasa
    penggunaan .3e menandakan "e" = penulisan ilmiah
    penggunaan .3g menandakan "g" = angka penting 
    penggunaan ,.3f menandakan ",f" = menambahkan tnada pemisah ribuan
    penggunaan >12.3f menandakan ">12" = merapikan kolom tabel 
"""
