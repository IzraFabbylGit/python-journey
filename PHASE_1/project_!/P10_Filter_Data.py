#Melakukan filter dta menggunakan ZIP, Enumerate

waktu = [0, 10, 2, 3, 4, 5] # Detik 
cacah = [120, 95, 78, 64, 52, 41] # Cacahan 
detektor = ["D1", "D2", "D1", "D3", "D2", "D1"] #Detektor yang digunakan untuk pengukuran

for a, b in enumerate(zip(waktu,cacah), start = 1) :
    print(f"t = {a} s -> {b}"
    )

