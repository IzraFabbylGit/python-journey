# pADA SESIN INI KITA AKAN MEMBUAT SESI TEBAK ANGKA
import random as rd

# Radnom generate
batas_bawah = 0
batas_atas = 100
angka_rahasia = rd.randint(batas_bawah, batas_atas)

# Penghitung percobaan
maksimal_percobaan = 7
penghitung_percobaan = 0

print(
    f"Tebak angka antara {batas_bawah}--{batas_atas}. Kamu punya {maksimal_percobaan} percobaan."
)
menang = False

while penghitung_percobaan < maksimal_percobaan:
    teks = input(f"Tebakan ke-{penghitung_percobaan + 1} : ").strip()
    if not teks.isdigit():
        print("Input bukan merupakan angka ")
        continue
    else:
        tebakan = int(teks)
    if tebakan < batas_bawah or tebakan > batas_atas:
        print("Tebakan melewati batas atas dan batas bawah!")
        continue
    penghitung_percobaan = penghitung_percobaan + 1
    if tebakan < angka_rahasia:
        print("Tebakan anda Terlalu Kecil!")
    elif tebakan > angka_rahasia:
        print("Tebakan anda terlalu Besar!")
    elif tebakan == angka_rahasia:
        print("Tebakan anda Tepat! SELAMAT!!")
        menang = True
        break

if menang == False:
    print(f"Kesempatan anda habis, Jawbannya adalah {angka_rahasia}!")
