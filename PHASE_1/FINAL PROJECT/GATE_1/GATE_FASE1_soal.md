# GATE FASE 1 — Python Journey

Total ±2 jam 15 menit. Kerjakan **sendiri**: tanpa AI, tanpa catatan, tanpa copy-paste dari proyek lama.
Boleh: dokumentasi resmi Python (docs.python.org), terminal, debugger, dan menjalankan kodemu sendiri.

**Catat jam mulaimu**, lalu kerjakan urut A → B → C. Batas waktu ada di tiap bagian.
Tidak ada kunci jawaban di file ini, dan tes yang menilai kodemu tidak kamu lihat.
Itu sengaja: kamu harus menguji kodemu sendiri dengan contoh di bawah dan contoh buatanmu.

## Syarat lulus Gate Fase 1
| Bagian | Syarat |
|---|---|
| A. Koding (90 menit) | skor ≥ 8 dari 10 fungsi lulus semua test case-nya |
| B. Tertulis (20 menit) | ≥ 3 dari 4 jawaban benar dan jelas |
| C. Bug hunt (15 menit) | 3 bug ketemu (baris + penyebab + perbaikan) |
| P13 | sudah lulus ✅ |

Kalau ada bagian yang kurang, kamu tidak mengulang semuanya. Bagian yang kurang saja yang diulang dengan soal baru.

---

## BAGIAN A — KODING (90 menit)

Pakai file `jawaban_starter.py`. Simpan salinannya sebagai `jawaban.py`, isi fungsi-fungsinya, jangan ubah nama
fungsi atau urutan parameter. Semua fungsi memakai **`return`**, bukan `print`.
Tiap soal punya contoh. Test sebenarnya mencakup lebih banyak kasus, termasuk kasus tepi.

**1. `baris_tabel(nama, nilai)`**
Kembalikan **string** dengan format: nama rata kiri lebar 8, lalu karakter `|`, lalu nilai rata kanan lebar 10 dengan 2 angka di belakang koma.
```
baris_tabel("Cs-137", 3.14159)  ->  "Cs-137  |      3.14"
```

**2. `kategori_dosis(dosis_msv)`**
Kembalikan `"aman"` jika dosis < 1, `"waspada"` jika 1 ≤ dosis < 20, `"bahaya"` jika dosis ≥ 20, dan `"invalid"` jika dosis negatif.
```
kategori_dosis(0.5) -> "aman"       kategori_dosis(-2) -> "invalid"
```

**3. `jumlah_kelipatan(n, k)`**
Jumlahkan semua bilangan dari 1 sampai n (n **ikut dihitung**) yang habis dibagi k. Pakai loop.
```
jumlah_kelipatan(10, 3) -> 18      # 3 + 6 + 9
```

**4. `statistik_sederhana(data)`**
Kembalikan **tuple** `(rata-rata, minimum, maksimum)` dari list angka. Jika list kosong, kembalikan `None`.
```
statistik_sederhana([48, 52, 50, 47, 53]) -> (50.0, 47, 53)
```

**5. `frekuensi_kata(teks)`**
Kembalikan **dictionary** yang menghitung berapa kali tiap kata muncul. Huruf besar dan kecil dianggap kata yang berbeda. Teks kosong menghasilkan `{}`.
```
frekuensi_kata("a b a c a b") -> {"a": 3, "b": 2, "c": 1}
```

**6. `sisa_inti(n0, t_half, t)`**
Kembalikan jumlah inti yang tersisa: N(t) = N0 × (1/2)^(t / T½).
```
sisa_inti(1000, 15, 15) -> 500.0     sisa_inti(1000, 15, 30) -> 250.0
```

**7. `kuadrat_genap(data)`**
Kembalikan **list** kuadrat dari bilangan genap saja, urutan tetap. **Wajib memakai list comprehension.**
```
kuadrat_genap([1, 2, 3, 4]) -> [4, 16]
```

**8. `potong(data)`**
Kembalikan **tuple** berisi empat hasil slicing dari `data`, berurutan: (a) dua elemen pertama, (b) tiga elemen terakhir,
(c) setiap elemen ke-2 mulai dari awal, (d) seluruh list dalam urutan terbalik. Jangan mengubah list aslinya.
```
potong([10, 20, 30, 40, 50, 60])
-> ([10, 20], [40, 50, 60], [10, 30, 50], [60, 50, 40, 30, 20, 10])
```

**9. `unik_terurut(data)`**
Kembalikan **list** berisi elemen unik dari `data`, terurut naik.
```
unik_terurut([3, 1, 2, 3, 1]) -> [1, 2, 3]
```

**10. `validasi_angka(teks)`**
Terima string. Kembalikan angka `float` jika string itu angka tidak negatif yang valid (hanya digit dengan paling banyak satu titik desimal, spasi di awal/akhir diabaikan). Selain itu kembalikan `None`.
```
validasi_angka("12.5") -> 12.5      validasi_angka("abc") -> None      validasi_angka("-3") -> None
```
Tidak boleh memakai `try/except` (belum kita pelajari).

---

## BAGIAN B — TERTULIS (20 menit, tanpa menjalankan kode)

Tulis di file `jawaban_tertulis.md` atau di chat. Jawaban singkat (1–3 kalimat per poin) dan dengan kata-katamu sendiri.

**B1.** Bandingkan `list`, `tuple`, `set`, dan `dict`. Untuk masing-masing, jawab: apakah punya urutan, apakah boleh diubah isinya (mutable), apakah menerima elemen duplikat, dan bagaimana mengakses elemennya.

**B2.** Prediksi output tiap potongan kode di bawah (tulis hasil cetaknya) dan jelaskan alasannya dalam satu kalimat.
```python
# (a)
a = [1, 2, 3]
b = a
b.append(4)
print(a)

# (b)
s = "abc"
s.upper()
print(s)

# (c)
def f(x):
    x = x + 1
    print(x)

r = f(1)
print(r)

# (d)
n = 10
def g():
    n = 5
    return n

g()
print(n)
```

**B3.** Jelaskan perbedaan `return` dan `print` di dalam fungsi. Kapan sebaiknya memakai masing-masing, dan apa akibatnya kalau kamu memakai `print` padahal seharusnya `return`? Berikan satu contoh dari proyekmu sendiri.

**B4.** Kenapa `0.1 + 0.2 == 0.3` bernilai `False`? Apa cara yang benar membandingkan dua float? Lalu, apa beda `/` dan `//`, dan berapa hasil `-7 // 2` dan `-7 % 3`?

---

## BAGIAN C — BUG HUNT (15 menit)

Buka file `bug_hunt.py`. Ada tiga fungsi, masing-masing berisi **satu bug**. Instruksi lengkap ada di dalam file.
Jawab dalam format ini untuk masing-masing:
```
Fungsi: ...
Baris: ...
Penyebab: ...
Perbaikan: ...
```

---

## Cara mengumpulkan
1. Kirim ke chat: isi `jawaban.py` (Bagian A), jawaban Bagian B, jawaban Bagian C, dan catatan jam mulai dan jam selesaimu.
2. Aku menjalankan test tersembunyi pada `jawaban.py`-mu, membaca Bagian B dan C, lalu mengirim skor dan koreksi.
3. Kalau waktu Bagian A lewat dari 90 menit, tetap kirim. Catat saja sudah berapa menit, dan tulis soal mana yang belum selesai.

Semangat. Kamu sudah menyelesaikan 13 proyek, jadi soal-soal ini jenis yang sudah kamu kerjakan.
