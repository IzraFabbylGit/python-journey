# Projek untuk melakukan perhitungan statistik manual dengan menggunakan list
import statistics
import math 


data_uji = [48, 52,50, 47, 53]

total = 0

# LOOP untuk menjumlahkan (sum)
for i in data_uji:
    total += i
print(total)

#Rata-rata
rata_rata = total / len(data_uji)
print(f"ini merupakan rata-rata dari list data_uji : {rata_rata}")

# Loop Untuk mencari min dan max
maksimum = data_uji[0]
for y in data_uji:
    if y > maksimum :
        maksimum = y 

print(f"nilai maksimum dari list adalah : {maksimum}")

minimum = data_uji[0]
for y in data_uji:
    if y < minimum : 
        minimum = y 

print(f"Nilai minimum dari list adalah : {minimum}")


#simpangan baku 
jumlah_kuadrat = 0
for x in data_uji :
    jumlah_kuadrat += (x - rata_rata) ** 2

varians = jumlah_kuadrat/(len(data_uji)-1)
simpangan_baku = math.sqrt(varians)
print(f"{simpangan_baku:.3f}")
print(f"{statistics.stdev(data_uji)}")

