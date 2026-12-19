# GATE FASE 1 (ULANG) — Python Journey

Soal baru, struktur sama dengan gate pertama. Total ±2 jam 15 menit.
Tanpa AI, tanpa catatan, tanpa copy-paste dari proyek lama.
Boleh: docs.python.org, terminal, debugger, dan menjalankan kodemu sendiri.

**Catat jam mulai dan jam selesaimu.** Tes yang menilai kodemu tidak kamu lihat; ujilah sendiri
dengan contoh di soal dan contoh buatanmu (terutama list kosong, nol, angka negatif, dan input aneh).

**Tips dari gate pertama (bukan bocoran, cuma kebiasaan baik):**
baca spesifikasi dan contoh format harfiah, perhatikan kasus tepi, dan ingat bahwa fungsi tanpa `return`
mengembalikan `None`.

## Syarat lulus
| Bagian | Syarat |
|---|---|
| A. Koding (90 menit) | ≥ 8 dari 10 fungsi lulus semua test case |
| B. Tertulis (20 menit) | ≥ 4 dari 5 jawaban benar dan jelas |
| C. Bug hunt (15 menit) | 3 bug: baris + penyebab yang benar + perbaikan |

---

## BAGIAN A — KODING (90 menit)

Simpan `jawaban_ulang_starter.py` sebagai `jawaban_ulang.py`, isi fungsinya. Jangan ubah nama
fungsi atau urutan parameter.

**1. `baris_isotop(nama, a_bq)`**
Kembalikan **string**: nama rata **kanan** lebar 8, lalu `:`, lalu nilai rata **kiri** lebar 10 dengan **1** angka di belakang koma, lalu `|`.
```
baris_isotop("Cs-137", 3.14159)  ->  "  Cs-137:3.1       |"
```

**2. `tingkat_aktivitas(a_bq)`**
`"rendah"` jika aktivitas < 1000, `"sedang"` jika 1000 sampai < 1.000.000, `"tinggi"` jika ≥ 1.000.000, dan `"invalid"` jika negatif.
```
tingkat_aktivitas(500) -> "rendah"      tingkat_aktivitas(-1) -> "invalid"
```

**3. `jumlah_ganjil(n)`**
Jumlahkan semua bilangan **ganjil** dari 1 sampai n (n ikut dihitung kalau ganjil). Pakai loop.
```
jumlah_ganjil(10) -> 25      # 1 + 3 + 5 + 7 + 9
```

**4. `rentang_data(data)`**
Kembalikan **tuple** `(minimum, maksimum, selisih)` dari list angka. List kosong → `None`.
```
rentang_data([3, 9, 1, 7]) -> (1, 9, 8)
```

**5. `hitung_isotop(daftar)`**
`daftar` adalah list nama isotop. Kembalikan **dictionary** berisi jumlah kemunculan tiap nama. List kosong → `{}`. Huruf besar/kecil dianggap berbeda.
```
hitung_isotop(["Cs-137", "Co-60", "Cs-137"]) -> {"Cs-137": 2, "Co-60": 1}
```

**6. `irisan_terurut(a, b)`**
Kembalikan **list** berisi elemen yang ada di **kedua** list `a` dan `b`, tanpa duplikat, terurut naik.
```
irisan_terurut([3, 1, 2, 2], [2, 3, 4]) -> [2, 3]
```

**7. `kuadrat_ganjil_positif(data)`**
Kembalikan **list** kuadrat dari bilangan yang **ganjil dan positif** saja, urutan tetap. **Wajib list comprehension.**
```
kuadrat_ganjil_positif([1, 2, 3, 4, 5]) -> [1, 9, 25]
```
Perhatikan: apakah bilangan negatif ganjil, misalnya `-3`, ikut atau tidak? Uji sendiri di terminal sebelum menulis kondisinya.

**8. `potong_baru(data)`**
Kembalikan **tuple** berisi empat hasil slicing, berurutan: (a) tiga elemen pertama, (b) dua elemen terakhir, (c) elemen pada indeks 1, 3, 5, ... (loncat 2, mulai dari indeks 1), (d) list tanpa elemen pertama dan tanpa elemen terakhir.
```
potong_baru([10, 20, 30, 40, 50, 60])
-> ([10, 20, 30], [50, 60], [20, 40, 60], [20, 30, 40, 50])
```

**9. `tambah_aman(daftar, item)`**
Kembalikan **list baru** berisi isi `daftar` ditambah `item` di akhir. **List `daftar` asli tidak boleh berubah.**
```
a = [1, 2]
r = tambah_aman(a, 3)     # r -> [1, 2, 3],  a tetap [1, 2]
```

**10. `ke_angka_bulat(teks)`**
Terima string. Kembalikan `int` jika string (setelah spasi di awal/akhir dibuang) adalah bilangan bulat, boleh diawali **satu** tanda minus. Selain itu kembalikan `None`. Tanpa `try/except`.
```
"12" -> 12     "-12" -> -12     " 7 " -> 7     "1.5" -> None     "abc" -> None     "" -> None
```

---

## BAGIAN B — TERTULIS (20 menit, tanpa menjalankan kode)

**B1.** Prediksi output (tulis hasil cetak atau error-nya) dan alasan satu kalimat. Jangan menjalankan kodenya.
```python
# (a)
x = [1, 2]
y = x[:]
y.append(3)
print(x)

# (b)
t = (1, 2, 3)
t[0] = 9

# (c)
def tambah(lst):
    lst.append(99)

d = [1]
tambah(d)
print(d)

# (d)
def kali(x):
    x = x * 2
    return x

n = 5
kali(n)
print(n)

# (e)
print(bool("False"), bool(""), bool([]))
```

**B2.** Kamu perlu menyimpan tiga hal. Untuk masing-masing, pilih `list`, `set`, atau `dict` dan beri alasan satu kalimat:
(1) pembacaan suhu sensor tiap menit, urutan penting dan nilai boleh sama;
(2) kumpulan nama isotop yang pernah muncul, tidak peduli urutan dan tidak boleh ganda;
(3) pasangan nama isotop dan waktu paruhnya.

**B3.** Kenapa `x = x + 1` di dalam fungsi tidak mengubah variabel di luar fungsi, sedangkan `lst.append(...)` di dalam fungsi **bisa** mengubah list di luar? Jelaskan dengan konsep scope dan mutable/immutable.

**B4.** Tulis hasil dari: `0.1 + 0.2 == 0.3`, `-9 // 4`, `-9 % 4`, dan `9 // 4.0`. Lalu tulis cara yang benar membandingkan dua float.

**B5.** Jelaskan dengan kata-katamu sendiri apa yang dilakukan `b = a` ketika `a` adalah list, dan apa bedanya dengan `b = a.copy()`.

---

## BAGIAN C — BUG HUNT (15 menit)
Buka `bug_hunt_ulang.py`. Format jawaban:
```
Fungsi: ...
Baris: ...
Penyebab: ...
Perbaikan: ...
```

---

## Cara mengumpulkan
Kirim ke chat: isi `jawaban_ulang.py`, jawaban Bagian B dan C, dan jam mulai serta jam selesai.
Aku menjalankan tes tersembunyi lalu mengirim skor dan koreksi.
