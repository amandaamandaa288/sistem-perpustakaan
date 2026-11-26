import sys

from perpustakaan.file_data import baca_csv, simpan_csv, simpan_json
from perpustakaan.proses import (
    buat_rekap,
    cari_buku,
    filter_kategori,
    hapus_duplikat,
    hitung_total_stok,
    status_buku,
)


def tampilkan_buku(data_buku):
    """Tampilkan daftar buku. Return: jumlah buku yang ditampilkan."""
    if not data_buku:
        print("Tidak ada buku yang ditemukan.")
        return 0

    for buku in data_buku:
        print(f"{buku['id']} | {buku['judul']} | "
              f"Stok: {buku['stok']} | {status_buku(buku['stok'])}")
    return len(data_buku)


def jalankan_menu(data_buku, jumlah_data_awal):
    """Jalankan satu menu utama. Return: 0 jika pengguna keluar."""
    while True:
        print("\n===== SISTEM PERPUSTAKAAN =====")
        print("1. Tampilkan buku")
        print("2. Cari buku")
        print("3. Filter kategori")
        print("4. Hitung total stok")
        print("5. Simpan rekap JSON")
        print("6. Simpan CSV tanpa duplikat")
        print("0. Keluar")

        try:
            pilihan = input("Pilih menu: ").strip()

            if pilihan == "1":
                tampilkan_buku(data_buku)

            elif pilihan == "2":
                kata_kunci = input("Masukkan judul buku: ").strip()
                if not kata_kunci:
                    print("Judul pencarian tidak boleh kosong.")
                else:
                    hasil = cari_buku(data_buku, kata_kunci)
                    tampilkan_buku(hasil)

            elif pilihan == "3":
                kategori = input("Masukkan kategori: ").strip()
                if not kategori:
                    print("Kategori tidak boleh kosong.")
                else:
                    hasil = filter_kategori(data_buku, kategori)
                    tampilkan_buku(hasil)

            elif pilihan == "4":
                print("Jumlah judul buku:", len(data_buku))
                print("Total stok buku:", hitung_total_stok(data_buku))

            elif pilihan == "5":
                rekap = buat_rekap(data_buku, jumlah_data_awal)
                nama_file = simpan_json(rekap, "output/rekap.json")
                print("Rekap tersimpan di:", nama_file)

            elif pilihan == "6":
                nama_file = simpan_csv(data_buku, "output/buku_bersih.csv")
                print("Data bersih tersimpan di:", nama_file)

            elif pilihan == "0":
                print("Terima kasih, program selesai.")
                return 0

            else:
                print("Menu tidak valid. Pilih angka 0 sampai 6.")

        except OSError as error:
            print("Gagal menyimpan file:", error)
        except (EOFError, KeyboardInterrupt):
            print("\nProgram dihentikan.")
            return 0


def main():
    """Muat CSV, bersihkan duplikat, lalu buka menu. Return: kode hasil."""
    nama_file = "data/data_buku.csv"
    if len(sys.argv) > 1:
        nama_file = sys.argv[1]  # Untuk menguji file CSV lain

    try:
        data_awal = baca_csv(nama_file)
    except (OSError, ValueError) as error:
        print("Gagal membaca data:", error)
        return 1

    data_buku = hapus_duplikat(data_awal)
    print("Data berhasil dimuat:", len(data_awal), "baris.")
    print("Buku unik:", len(data_buku))
    print("Duplikat:", len(data_awal) - len(data_buku))
    return jalankan_menu(data_buku, len(data_awal))


if __name__ == "__main__":
    sys.exit(main())

