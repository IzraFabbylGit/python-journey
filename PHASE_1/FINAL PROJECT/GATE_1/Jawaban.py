"""GATE FASE 1 - BAGIAN A. Simpan sebagai jawaban.py lalu isi tiap fungsi.
Jangan ganti nama fungsi dan urutan parameternya. Tidak ada input() / print() yang diperlukan.
"""
import math  # boleh dipakai kalau perlu


def baris_tabel(nama, nilai):
    return (f"{nama:<8}|{float(nilai):>10.2f}")


def kategori_dosis(dosis_msv):
    if dosis_msv >= 1 and dosis_msv < 20 :
        return "waspada"
    elif dosis_msv >= 20 :
        return "bahaya"
    elif dosis_msv < 1 and dosis_msv >=0 :
        return "aman"
    else : 
        return "invalid"


def jumlah_kelipatan(n, k):
    total = 0
    for i in range (1, n+1) :
        if i % k == 0 :
            total += i
    return total


def statistik_sederhana(data):
    if bool(data) == True :
        if len(data) >=1:
            total = 0
            for i in data :
                total += i
                rata_rata = total/len(data)
        else : 
            "Masukan minimal 2 data"
        minimum = data[0]
        for i in data : 
            if i < minimum :
                minimum = i 
        maksimum = data[0]
        for i in data : 
            if i > maksimum :
                maksimum = i
        return rata_rata, minimum, maksimum
    else :
        return None

def frekuensi_kata(teks):
    hasil = {}
    for i in teks.split():
        if i in hasil : 
            hasil [i] = hasil [i] + 1
        else :
            hasil[i] = 1
    return hasil


def sisa_inti(n0, t_half, t):
    N_t = n0*((1/2)**(t/t_half))
    return N_t


def kuadrat_genap(data):
    teks = [i**2 for i in data if i % 2 == 0] 
    return teks 


def potong(data):
    a = data[:2]
    b = data [-3:]
    c = data [::2]
    d = data [::-1]
    return a, b, c, d


def unik_terurut(data):
    if isinstance(data,list):
        unik = sorted(set(data))
        return unik
    else:
        "eror"


def validasi_angka(teks):
    while True : 
        trim = teks.strip()
        if not trim.replace(".", "", 1).isdigit() :
            return None
        else : 
            return float(teks)

