import unittest
from perpustakaan.file_data import baca_csv
from perpustakaan.proses import (
    buat_rekap,
    cari_buku,
    filter_kategori,
    hapus_duplikat,
    hitung_total_stok,
    status_buku,
)


class TestPerpustakaan(unittest.TestCase):
    def setUp(self):
        self.data_awal = baca_csv("data/data_buku.csv")
        self.data_buku = hapus_duplikat(self.data_awal)

    def test_hapus_duplikat(self):
        self.assertEqual(len(self.data_awal), 7)
        self.assertEqual(len(self.data_buku), 6)

    def test_pencarian(self):
        self.assertEqual(len(cari_buku(self.data_buku, "python")), 1)
        self.assertEqual(cari_buku(self.data_buku, "komik"), [])

    def test_filter(self):
        self.assertEqual(len(filter_kategori(self.data_buku, "teknologi")), 3)

    def test_stok(self):
        self.assertEqual(hitung_total_stok(self.data_buku), 20)
        self.assertEqual(status_buku(0), "Habis")
        self.assertEqual(status_buku(-1), "Data tidak valid")

    def test_rekap(self):
        rekap = buat_rekap(self.data_buku, len(self.data_awal))
        self.assertEqual(rekap["jumlah_duplikat"], 1)
        self.assertEqual(rekap["jumlah_per_kategori"]["Teknologi"], 3)

    def test_file_kosong(self):
        self.assertEqual(baca_csv("data/data_kosong.csv"), [])

    def test_file_salah(self):
        with self.assertRaises(ValueError):
            baca_csv("data/data_error.csv")

    def test_file_tidak_ada(self):
        with self.assertRaises(FileNotFoundError):
            baca_csv("data/tidak_ada.csv")


if __name__ == "__main__":
    unittest.main()

