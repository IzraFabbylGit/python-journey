"""Data type ada 4 kurang lebih YAITU LIST,TUPLE,SET,DICTIONARY"""

# List, merupakan sebuah urutan, bisa diubah langsung imutable, bisa di duplikasi
# Maksud dair bisa duplikasi adalah nilai atau karakter didalammnya bisa sama
"""
L1 = [[1, 2, 3], [1, 5, 4], [4, 5, 6]]
print(L1)
print(type(L1))
print(f"pada list berikut bahwa {L1}, merupakan list yang baik")

L = input("Masukan angka untuk dibuat list : ")
print(f"[{L}],[{L}],[{L}]")
"""
L1 = [[1, 2, 3], [1, 5, 4], [4, 5, 6]]
print(L1[1]) #extracting list

"""TUPLE
    Sama seperti list tapi dia menggunakan tanda kurung (),
    Tuple tidak bisa dirubah dan tidak ada pengulangan
"""

T1 = (1, 2, 3, 5, 6, 8)
print(T1[3])
T2 = T1 + (3, 5, 6 )# Adding tuples 
print (T2[8]) #extracting tuples


"""DICTIONARY
    Seperti pasangan key dan value, bisa nampili salah satunya atau bahkan dua-duanya 
    Dictionary ditandai dnegan kurung kurawal {}
"""

D1= {'a': 2, 'b': 3, 'c': 4 }
print ()