ke_hari = {
    "tahun" : 365.25,
    "bulan" : 30.4375,
    "minggu" : 7.609375,
    "hari" : 1,
    "jam"  : 1/24,
}


def konversi_waktu (nilai, dari, ke):
    dalam_hari = nilai * ke_hari[dari] #SATUAN AWAL
    hasil = dalam_hari / ke_hari[ke]
    return hasil 
    
print(konversi_waktu(1,"hari", "tahun"))
print(konversi_waktu(1,"tahun", "bulan"))
print(konversi_waktu(10,"minggu", "hari"))




#fungsi minta satuan
#def minta_satuan ():
#    while True :
#        satuan = input("Masukan satuan yang digunakan : "
#                    ).strip(
#                    ).lower()
#        if satuan in ke_hari :
#            return satuan
#        print("Satuan TIDAK VALID !")
#
## Fungsi konversi satuan waktu, Asumsi 1 tahun 365 hari tanpa tahun kabisat
#def konversi_satuan_waktu(nilai, dari, ke):
#    
#
#
#konversi_waktu(1, "tahun", "hari")          # 365.25
#konversi_waktu(365.25, "hari", "tahun")     #1.0
#konversi_waktu(1, "tahun", "bulan")         #12.0
#konversi_waktu(10, "hari", "hari")          #10.0
#

