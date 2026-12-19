B1. 
    List : ordered, bisa diubah(mutable), bisa duplikat, akses , misal L=[1,2,3], Urutannya dari , L[0]=1, L[1]=2, 2=3, maka mengkasesnya L[0] = hasilnya 1, L=[star:stop]
    tuple : ordered, tidak bisa diubah (imutable), bisa duplikat, T=(...), cara mengakses -> T[start:stop]
    set : non ordered, bisa ditambah/remova saja, ga bisa ubah nilainya, tak bisa duplikat, S = {....}, cara mengakses -> i in S 
    dict : orderes, mutable, bisa diubah (mutable), D = {key : Value}, cara mengakses -> D["key"]

B2. 
# (a)
a = [1, 2, 3]
b = a
b.append(4)
print(a)

# Prediksi : a = [1, 2, 3, 4] -> Karena yang di prit adalah a, dan b telah menduplikat a, sehhngga ketika b dikjenai append(4), maka di a juga ditambahkan 4 trsebut menjadi a = [1, 2, 3, 4]. 


# (b)
s = "abc"
s.upper()
print(s)

# Prediksi : s = "abc", Karena s.upper tidak disimpan di suatu variable sehingga ketika di panggil print(s), maka nilai s nya akan tetap yang awal yaitu "abc". fungsi upper() tidak disimpan di variabel. 


# (c)
def f(x):
    x = x + 1
    print(x)

r = f(1)
print(r)


# Prediksi : r = 2, karena di dalam func nya x = x + 1, jika input nya 1 maka hasil ouputnya adalah x = 1 + 1, sehingga x = 2, itulah yang terjadi pada r. sedangkan pada print(r), akan menampilkan none, karena pada fungsi f(x) sudah ada print, sehingga akan menampilkan none.


# (d)
n = 10
def g():
    n = 5
    return n

g()
print(n)

# PREDIKSI : hasil g() tidak akan memunculkan nilai apa apa karena fungsinya return bukan print(), kemudian pada print(n) akan menampilkan 10, karean nilai n=10 diawal sudah di inisiasi.

B3. 
Perbedaan return dan print pada fungsi 

    a. Return, hanya akan mengembalikan suatu nilai, ketika fungsi diakhiri return, maka dia akan menyimpan nilai/variabel yang di return TANPA MEMUNCULKANNYA , variabel yang di return bisa digunakan kembali nantinya 
    b. Print, berbeda dengan return, Print akan menampilkannya apa yang ada di dalam print tersebu ketika functonnya di panggil secara otomatis, berbeda dengan return. jika function diakhiri print TANPA return, Maka tidak bisa digunakan kembali var di dalam function tersebut. 


B4. Kenapa 0.1 + 0.2 == 0.3 bernilai False? Apa cara yang benar membandingkan dua float? Lalu, apa beda / dan //, dan berapa hasil -7 // 2 dan -7 % 3?
JAWAB :
    - 0.1 + 0.2 == 0.3, bernilai FALSE, karena keterbatasan komputer dalam menyimpan inforamasi bihner, dimana 0.1+0.2 akan menghasilkan 0.3000000004, sehingga tidak akan bernilai TRUE, KECUALI digunakan fungsi round untuk membulatkan, maka bisa dibandingkan dna menjadi TRUE. 
    - kalau mau membandingkan dua float, lebih baik pakai rounding ke berapa angka belakang koma biar fix dan pas. 
    - bedanya / dengan //, dari output, / menghasilkan float, sedangkan // menghasilkan int, // atau dikenal floor divide, otomatis rounding sehingga int, sedangkan / akan menghasilkan float. 
    - hasil dari -7 // 2  adalah  -4, karena dilakukan pembulatan ke bawah dari yang hasilnya -3.5 dibulatkan kebawah maka menjadi -4. 
    - Hasil dari -7 % 3 adalah 2
