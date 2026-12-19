import math

def minta_angka(pesan):
    while True:
        teks = input(pesan).strip()
        try:
            angka = float(teks)
        except ValueError:
            print("Bukan angka !")          
            continue
        if not math.isfinite(angka) :                    # angka tidak terbatas (nan/inf)
            print("Angka tidak terbatas nan /inf")
            continue
        if angka < 0 :                    
            print("Angka bernilai negatif, Harus Positif")
            continue
        return angka

#pesan yang beda kalau " bukan bilangan bulat!"
#"diluar rentang"
def minta_bulat (pesan, minimum, maksimum) : 
    while True : 
        trim = input(pesan).strip()
        try :
            angka_bul = int(trim)
        except ValueError:
            print("HARAP MASUKAN ANGKA BERUPA BILANGAN BULAT!")
            continue 
        if angka_bul < minimum or angka_bul > maksimum :
            print(f"masukan angka di rentang {minimum} dan {maksimum}")
            continue
        return angka_bul

def minta_pilihan (pesan, daftar_valid):
    while True :
        trim = input(pesan).strip().lower()
        for pilihan in daftar_valid :
            if trim == pilihan.lower() :
                return pilihan
        print("Pilihan tidak Valid")

