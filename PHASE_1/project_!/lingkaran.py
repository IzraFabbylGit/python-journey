import math as mh

pi = mh.pi

#Input nilai jari-jari
r = float(input("MASUKAN NILAI JARI-JARI LINGKARAN dalam cm : "))

# Rumus luas lingkaran
luas = pi * r**2
print(f"Luas lingkaran dengan jari-jari {r} adalah : {luas:.3f} cm2")

# Keliling lingkarna

keliling = 2 * pi * r
print(f"Keliling lingkaran dengan jari-jari {r} adalah : {keliling:.3f} cm")

# Volume dan luas permukaan bola

vol_bola = 4/3 * pi * r**3
print(f"Volume bola dengan jari-jari {r} adalah : {vol_bola:.3f} cm3")

luas_permukaan_bola = 4 * pi * r**2
print(f"Luas permukaan bola dengan jari-jari {r} adalah : {luas_permukaan_bola:.3f} cm2")



"""Note 
    penggunaan .3f menandakan "f"= desimal biasa
    penggunaan .3e menandakan "e" = penulisan ilmiah
    penggunaan .3g menandakan "g" = angka penting 
    penggunaan ,.3f menandakan ",f" = menambahkan tnada pemisah ribuan
    penggunaan >12.3f menandakan ">12" = merapikan kolom tabel 
"""
