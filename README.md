# Sistem Perpustakaan CLI

## Deskripsi

Sistem Perpustakaan CLI merupakan aplikasi pengolahan data buku berbasis command line menggunakan Python. Aplikasi ini membantu petugas perpustakaan menampilkan, mencari, memfilter, menghitung stok, dan membersihkan data buku yang memiliki ID ganda. Hasil pengolahan dapat disimpan dalam format CSV dan JSON.

## Identitas

- Nama: Marta Amanda
- NIM: 25.83.1235
- Program Studi: S1 Teknik Komputer
- Mata Kuliah: Pemrograman Dasar
- Universitas: Universitas Amikom Yogyakarta

## Fitur Aplikasi

1. Menampilkan seluruh data buku beserta status stok.
2. Mencari buku berdasarkan judul.
3. Memfilter buku berdasarkan kategori.
4. Menghitung jumlah judul dan total stok buku.
5. Menyimpan rekap data ke file JSON.
6. Menghapus ID duplikat secara otomatis saat data dimuat dan menyimpan data bersih ke file CSV.

## Struktur Program

```text
sistem-perpustakaan/
├── main.py
├── README.md
├── perpustakaan/
│   ├── file_data.py
│   └── proses.py
├── data/
│   ├── data_buku.csv
│   ├── data_error.csv
│   └── data_kosong.csv
├── output/
│   ├── buku_bersih.csv
│   └── rekap.json
└── test/
    └── test_program.py
```

| File/Folder | Keterangan |
| --- | --- |
| `main.py` | Menjalankan aplikasi dan menampilkan menu utama. |
| `perpustakaan/file_data.py` | Membaca dan memvalidasi CSV serta menyimpan CSV dan JSON. |
| `perpustakaan/proses.py` | Mengolah data buku, pencarian, filter, stok, duplikat, dan rekap. |
| `data/` | Menyimpan file input CSV. |
| `output/` | Menyimpan file hasil pengolahan data. |
| `test/test_program.py` | Berisi pengujian fungsi menggunakan unittest. |

Folder `output/` dibuat otomatis jika belum tersedia saat hasil disimpan.

## Package dan Dependency

Aplikasi menggunakan Python 3 dan package buatan sendiri bernama `perpustakaan`. Standard library yang digunakan:

| Library | Kegunaan |
| --- | --- |
| `csv` | Membaca dan menulis file CSV. |
| `json` | Menyimpan hasil rekap dalam format JSON. |
| `os` | Membuat folder output. |
| `sys` | Membaca argumen command line dan mengatur kode keluar program. |
| `unittest` | Melakukan pengujian otomatis. |

Tidak ada dependency eksternal sehingga tidak perlu menjalankan `pip install`.

## Cara Menjalankan Aplikasi

1. Pastikan Python 3 sudah terpasang dengan menjalankan:

   ```bash
   python --version
   ```

2. Unduh atau clone repository proyek, lalu buka terminal pada folder utama yang berisi `main.py`.
3. Jalankan perintah berikut:

   ```bash
   python main.py
   ```

4. Pilih menu yang tersedia dengan memasukkan angka 0 sampai 6.

   ```text
   ===== SISTEM PERPUSTAKAAN =====
   1. Tampilkan buku
   2. Cari buku
   3. Filter kategori
   4. Hitung total stok
   5. Simpan rekap JSON
   6. Simpan CSV tanpa duplikat
   0. Keluar
   ```

Jika perintah `python` tidak tersedia, gunakan `python3` atau `py` sesuai instalasi Python pada komputer.

## Format Input dan Output

File input utama adalah `data/data_buku.csv` dengan kolom berikut:

```csv
id,judul,penulis,kategori,tahun,stok
```

Kolom `tahun` harus berupa bilangan bulat positif dan `stok` harus berupa bilangan bulat nol atau lebih. ID, judul, penulis, dan kategori tidak boleh kosong. Jika ditemukan ID yang sama, program mempertahankan data pertama.

Berdasarkan data contoh pada laporan, hasil pengolahan adalah:

- Jumlah data awal: 7 baris.
- Jumlah buku unik: 6 judul.
- Jumlah duplikat: 1 baris.
- Total stok: 20 buku.

Pilih menu 5 untuk menghasilkan `output/rekap.json` dan menu 6 untuk menghasilkan `output/buku_bersih.csv`. File input asli tidak diubah. File output dengan nama yang sama akan ditimpa ketika disimpan kembali.

## Pengujian dan Penanganan Error

Jalankan pengujian otomatis dari folder utama proyek:

```bash
python -m unittest discover -s test -v
```

Terdapat 8 skenario pengujian yang mencakup penghapusan duplikat, pencarian, filter, stok, rekap, file kosong, data tidak valid, dan file tidak ditemukan.

Untuk mencoba data dengan stok tidak valid:

```bash
python main.py data/data_error.csv
```

Program akan menampilkan pesan kesalahan karena stok berisi teks `banyak`, bukan angka.

Untuk mencoba file CSV yang hanya berisi header:

```bash
python main.py data/data_kosong.csv
```

Program tetap dapat menampilkan menu dengan jumlah data dan stok nol.

Untuk mencoba file yang tidak ditemukan (pastikan file tersebut memang tidak ada):

```bash
python main.py data/tidak_ada.csv
```

Program akan menampilkan pesan gagal membaca data. Program juga menangani pilihan menu tidak valid, kata kunci pencarian kosong, dan kategori kosong.

## Referensi dan Bantuan AI

- Dokumentasi Python: https://docs.python.org/3/
- Dokumentasi standard library: https://docs.python.org/3/library/
- Bantuan AI: ChatGPT digunakan sebagai pendukung pembelajaran dan penyusunan dokumentasi program.
