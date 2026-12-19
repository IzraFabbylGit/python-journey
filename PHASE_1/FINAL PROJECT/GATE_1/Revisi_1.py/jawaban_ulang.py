"""GATE FASE 1 (ULANG) - BAGIAN A. Simpan sebagai jawaban_ulang.py lalu isi tiap fungsi.
Jangan ganti nama fungsi dan urutan parameternya. Tidak perlu input() / print().
Semua fungsi memakai return.
"""
import math  # boleh dipakai kalau perlu


def baris_isotop(nama, a_bq):
    return (f"{nama:>8}:{a_bq:<10.1f}|")


def tingkat_aktivitas(a_bq):
    if a_bq >= 0 and a_bq < 1000 : 
        return "rendah"
    elif a_bq >= 1000 and a_bq < 1000000 : 
        return "sedang"
    elif a_bq >= 1000000 : 
        return "tinggi"
    else : 
        return "invalid"


def jumlah_ganjil(n):
    total_ganjil = 0
    for i in range(1,n+1) :
        if i % 2 == 1 :
            total_ganjil += i
    return total_ganjil


def rentang_data(data):
    if bool(data) == True : 
        if len(data) >=1 :
            minimum = data[0]
            for i in data :
                if i < minimum :
                    minimum = i
            maksimum = data[0]
            for i in data : 
                if i > maksimum :
                    maksimum = i 
            selisih = maksimum - minimum
        return minimum, maksimum, selisih
    else : 
        return None


def hitung_isotop(daftar):
    hasil = {}
    for i in daftar: 
        if i in hasil : 
            hasil[i] +=  1
        else : 
            hasil[i] = 1
    return hasil


def irisan_terurut(a, b):
    if isinstance(a,list) and isinstance(b,list) :
        c = set(a) & set(b)
        return sorted(c)
    else : 
        return None


def kuadrat_ganjil_positif(data):
    return [i**2 for i in data if i > 0  and i % 2 == 1]


def potong_baru(data):
    """ [10, 20, 30, 40, 50, 60] """
    a = data [:3]
    b = data [-2:]
    c = data [1::2]
    d = data [1:-1]
    return a, b, c, d 


def tambah_aman(daftar, item):
    salinan = daftar.copy()
    salinan.append(item)
    return salinan


def ke_angka_bulat(teks):
    while True : 
        trim = teks.strip()
        if not trim.replace("-", "", 1).isdigit() and trim.startswith("-"):
            return None
        else : 
            return int(teks)
