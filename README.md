# Radioactive Decay CLI
Program untuk menampilkan list radioisotop dan disertai fitur menghitung konstanta peluruhan 
dan perhitungan fraksi serta aktivitas pada (t) ke berapa sesuai dengan keinginan 

## Fitur   (4 menu, 1 baris per menu)
Terdiri dari 4 menu utama yaitu : 
  1. lihat_daftar_isotop : menampilkan  daftar isotop yang ada pada dictionary pada data dari IAEA Livechart
  2. menu_lambda : melakukan perhitungan pada konstanta peluruhan pada tiap radioisotop yang dipilih
  3. menu_aktivitas : melakukan perhitungan atas aktivitas radioisotop terpilih pada (t) yang diinginkan. (Asumsi 1 tahun = 365.25)
  4. menu_waktu_fraksi : melakukan perhitungan pada "kapan" fraksi yang diinginkan itu tercapai 

## Cara menjalankan 
jalankan file P13_Last_Project maka program akan berjalan. 

## Contoh output   (tempel 1 contoh nyata, misal menu 3 I-131)
  Silahkan Pilih Angka Pada Menu untuk melanjutkan : 3
  Masukan Isotop (contoh: isotop-231) : 100
  Isotop tidak ditemukan!
  Masukan Isotop (contoh: isotop-231) : i-131
  Masukan Aktivitas Awal isotop : 100
  Masukan nilai t : 10
  Masukan satuan t (tahun/bulan/minggu/hari/jam/menit) : hari
  Aktivitas I-131 pada 10.0 hari adalah 4.21594e+01
  
## Yang kupelajari   (3 poin: fungsi, validasi input, dictionary)
  fungsi, program ini berjalan dengan berbagai fungsi yang salihng terintegrasi untuk melakukan perhitungan dan penampilan menu 
  validasi input, beberapa fungsi digunakan untuk memvalidasi input yang diberikan agar tidak terjadi eror dan program berhenti 
  dictionary, dilengkpai dengan 2 dictionary utama, yaitu dictionari radioisotop, dan dictionary satuan. mempelajari cara merefer key dan vallues pada dictionar



