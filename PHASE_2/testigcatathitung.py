# import modul_P1 as mp
# import zfmodul as zf
import datetime as dt

# Menu lihat RIwayat


def catat_riwayat(isotop, a0, t, satuan, hasil):
    waktu = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    baris = f"{waktu} | {isotop} | A0 = {a0} | t={t} {satuan} | A={hasil:.5e} \n"
    with open("riwayat.txt", "a", encoding="utf-8") as f:
        f.write(f"{baris}")


# MENAMPILKAN RIWAYAT
def tampilkan_riwayat():
    try:
        with open("riwayat.txt", "r", encoding="utf-8") as f:
            for nomor, baris in enumerate(f, start=1):
                print(f"{nomor}. {baris.strip()}")
    except FileNotFoundError:
        print("Belum ada riwayat")
