import csv
import json
import os

KOLOM = ["id", "judul", "penulis", "kategori", "tahun", "stok"]


def baca_csv(nama_file):
    """Baca dan validasi CSV. Return: list dictionary data buku."""
    data_buku = []

    with open(nama_file, "r", encoding="utf-8-sig", newline="") as file:
        pembaca = csv.DictReader(file)

        if not pembaca.fieldnames or not set(KOLOM).issubset(pembaca.fieldnames):
            raise ValueError("Header CSV tidak lengkap atau tidak ada.")

        for nomor, baris in enumerate(pembaca, start=2):
            try:
                if None in baris:
                    raise ValueError("Jumlah kolom berlebih.")

                buku = {
                    "id": baris["id"].strip().upper(),
                    "judul": baris["judul"].strip(),
                    "penulis": baris["penulis"].strip(),
                    "kategori": baris["kategori"].strip(),
                    "tahun": int(baris["tahun"]),
                    "stok": int(baris["stok"]),
                }

                if not all([buku["id"], buku["judul"],
                            buku["penulis"], buku["kategori"]]):
                    raise ValueError("Ada data buku yang kosong.")
                if buku["tahun"] <= 0 or buku["stok"] < 0:
                    raise ValueError("Tahun atau stok tidak valid.")

            except (ValueError, TypeError, AttributeError) as error:
                raise ValueError(f"Kesalahan CSV pada baris {nomor}: {error}") from error

            data_buku.append(buku)

    return data_buku


def simpan_json(data, nama_file):
    """Simpan dictionary ke JSON. Return: nama file keluaran."""
    os.makedirs("output", exist_ok=True)
    with open(nama_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
    return nama_file


def simpan_csv(data_buku, nama_file):
    """Simpan list buku ke CSV. Return: nama file keluaran."""
    os.makedirs("output", exist_ok=True)
    with open(nama_file, "w", encoding="utf-8", newline="") as file:
        penulis = csv.DictWriter(file, fieldnames=KOLOM)
        penulis.writeheader()
        penulis.writerows(data_buku)
    return nama_file

