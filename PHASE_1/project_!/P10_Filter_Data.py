# Melakukan filter dta menggunakan ZIP, Enumerate

waktu = [0, 1, 2, 3, 4, 5]  # Detik
cacah = [120, 95, 78, 64, 52, 41]  # Cacahan
detektor = [
    "D1",
    "D2",
    "D1",
    "D3",
    "D2",
    "D1",
]  # Detektor yang digunakan untuk pengukuran

for a, b in enumerate(zip(waktu, cacah), 1):
    print(f"{a}. t = {b[0]} s -> {b[1]}")

# Versi Loop Biasa
L1 = []
for i in cacah:
    if i > 60:
        L1.append(i)  # menambahkan ke dalam list

print(L1)

# versi comprehension
L2 = [i for i in cacah if i > 60]
print(L2)

print(L1 == L2)

# Tugas 4
S1 = sorted(set(detektor))
print(len(S1))
print(S1)

# Tugas 5 Slicing
print(cacah[-3:])
print(cacah[:2])
