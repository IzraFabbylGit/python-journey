import zfismodul as zf
import math 
isotop_dict = {
    "C-14": (5700, "tahun"),
    "Co-60": (5.27, "tahun"),
    "I-131": (8.0252, "hari"),
    "Cs-137": (30, "tahun"),
    "Th-232": (1.4 * 10**10, "tahun"),
    "U-235": (7.04 * 10**8, "tahun"),
    "U-233": (1.5919 * 10**5, "tahun"),
    "U-238": (4.468 * 10**9, "tahun"),
    "Am-241": (432.6, "tahun"),
    "Pu-239": (24110, "tahun"),
}


nama_isotop = "Nama Isotop"
waktu_peluruhan = "Waktu Peluruhan"
print(f"{nama_isotop:>10}, {waktu_peluruhan:>28}")
for a, b in isotop_dict.items():
    print(f"{a:>10} {b[0]:>23.3e} {b[1]}")

#def minta_isotop():
#    while True :
#        input_isotop = input("Masukan Isotop (contoh: isotop-231) : ").strip().capitalize()
#        if input_isotop in isotop_dict :
#            return input_isotop
#        print("Isotop tidak ditemukan!")
#
#def minta_angka(pesan) :
#    while True : 
#        teks = input(pesan).strip()
#        if not teks.isdigit() :
#            print("HARAP MASUKAN ANGKA SAJA, coba lagi")
#            continue
#        return float(teks)
#
print("0.5".isdigit()) # False
print("0.5".replace(".","",1).isdigit()) #True

teks = "0.5"
print(teks.replace(".", "", 1))
print(float(teks.replace(".", "", 1)))

#def menu_waktu_fraksi ():
#    isotop = minta_isotop()
#    waktu_paruh, satuan  = isotop_dict[isotop]
#    while True :
#        inp_fraksi = minta_angka("Masukan fraksi 0 < x < 1 : " )
#        if not (inp_fraksi > 0 and inp_fraksi < 1):
#            break
#        print("Fraksi Harus antara 0 dan 1 !")
#    waktu = zf.waktu_mencapai_fraksi(waktu_paruh,inp_fraksi)        
#    print(f"untuk {isotop} mencapai {inp_fraksi} adalah {waktu:.5e} {satuan}")
#
#menu_waktu_fraksi()
