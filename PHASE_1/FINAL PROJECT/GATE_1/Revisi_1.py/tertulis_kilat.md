# P1
s = "abc"
t = s
t += "d"
print(s, t)

"""
Output : abc abcd

ALASAN : t menduplikat s dengan kondisi t inependent variable, kemudian t ditambahkan karakter "d", sehingga t = "abcd" 
"""



# P2
a = [1, 2]
b = a
b = b + [3]
print(a, b)

"""
Output : [1,2] [1, 2, 3]

Alasan : b menduplikat isi dari list a, yaitu [1, 2], kemudian b mendapat penambahan [3], sehingga list b menjadi [1, 2, 3], hal ini tidk mempegaruhi list a karena. kalau baris ab = b + [3] digunakan b.append(). maka akan mempengaruhi list a. 
""""

# P3
print(-11 // 4, -11 % 4, 11 // 4.0)

"""
Output : -3 1 2.0

Alasan : 
peratma pembagian floor menghasilkan nilai -2.75 sehingg adibulatkan kebwah menjadi 3.
kedua modulo, sisanya adalah 1 karena 4*-3 = -12 untuk menjadi -11 maka ditambah 1. 
ketiga pembagian floor dengan float, hasilnya adlah 2,75 dibulatkan kebawah menjadi 2.0 karena pembagianya float, maka hasilnya ikut float
""'