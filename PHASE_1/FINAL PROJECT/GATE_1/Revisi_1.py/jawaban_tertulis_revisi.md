# (a)
x = [1, 2]
y = x[:]
y.append(3)
print(x)


""" PREDIKSI 
OUTPUT : x = [1,2], 
ALASAN = y melakukan indexing pada x dan menduplikat x sekaligus indepenent ,  sehingga perintah print(x) akan memunculkan list x tanpa adanya append. dengan kata lain, y.append(3) tidak terjadi apa apa pada x dan y itu sendiri

Jika y = x, maka y satu list dengan  x sehingga x nya nanti ikut ter-append. ini dua hal yang berbeda. 
"""



# (b)
t = (1, 2, 3)
t[0] = 9

""" PREDIKSI 
OUTPUT : menghasilkan output eror karean t merupakan tuple yang dimana untuk melakukan indexing ataupun adding tidak dapat dengan begtu. pada tuple indexing dilakukan dengan start step yaitu 
t[start:stop].
"""


# (c)
def tambah(lst):
    lst.append(99)

d = [1]
tambah(d)
print(d)


""" PREDIKSI 
OUTPUT : [1, 99]
ALASAN : Fungsi tambah(), itu memberikan append ( menambahkan item pada list), sehingga ketika dikenai pada d, list d menambah item baru yaitu 99. kenapa ini bisa, karena list itu mutable, kemudian pada fungsi, append tidak disimpan pada suatu variabel, sehingga ttap mengenai d.
"""

# (d)
def kali(x):
    x = x * 2
    return x

n = 5
kali(n)
print(n)

""" Prediksi 
OUTPUT : 5, karena print menampilkan nilai n yaitu 5. hal ini karena fungsi kali(x) diakkhiri dengan return dan kali(n) tidak dikenai perintah print() sehingga tidak ditampilkan. 
"""



# (e)
print(bool("False"), bool(""), bool([]))

"""
OUTPUT : True False False
Alasan : yang pertama itu menguji nilai bool dari string "False",dalam string, jika stringnya ada isi/ tidak kosong, maka nilainya True dan dipertama tersebut stringnya ada isinya sehingga nilainya True, begitupun pada yang kedua, stringnya kosong, sehingga false. Kemudian yang ketiga, itu merupakan list, jika listnya kosong maka nilainya akan False, sehingga memunculkan False.
"""




B2. 
1, list : urutan penting dan nilainya boleh sama  
2, set : tidak boleh ganda, urutan tidak terlalu dipedulikan
3, dict : karena pasangan, dictionary ocock, dengan pasangan key,value nya 


B3. 
karena di dalam fungsi, sebuah variabel yang di defiisikan, akan tetap berada di dalam fungsi tersebut dan tidak mempengaruhi varaibel di luar fungsi, inilah bersifat imutable. sedangkan, 
pada lst.append(), type datanya merupakan list, dengan list itu merupakan mutable, sehingga bisa mempengaruhi list di luar ketika dikenai fungsi tersebut. 


B4. Tulis hasil dari: 0.1 + 0.2 == 0.3, -9 // 4, -9 % 4, dan 9 // 4.0. Lalu tulis cara yang benar membandingkan dua float.

    a. 0.1 + 0.2 == 0.3 -> False
    b. -9 // 4 = -3
    c. -9 % 4 = -3
    d. 9 // 4.0 = 2
    e. untuk membandingkan dua float bisa ibantu dengan menggunakan math.isclose(a,b).round(), kalau hanya roudn doanv nnti bisa meleset, jadi bisa pakai isclose ya. selian itu 0.1+0.2 == 0.3 itu false, karena keterbatasan komputer juga. 


B5. B5. Jelaskan dengan kata-katamu sendiri apa yang dilakukan b = a ketika a adalah list, dan apa bedanya dengan b = a.copy().

b = a ketika a adalah list -> b menduplikasi a, dan ketika b dikenai append atau apapun perubahan pada b, maka berdampak pada list a juga, sedangkan 
b = a.copy() -> b tetap menduplikasi a, tetapi tiak linked ke a, dengan kata lain, b adalah list yang berbeda walau isi dari listnya persis dengan a, ketika b dikenai atau mengalami perubahan, ini tidak akan mempengaruhi list a.  