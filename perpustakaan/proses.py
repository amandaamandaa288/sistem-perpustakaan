def hapus_duplikat(data_buku):
    """Kembalikan list buku tanpa ID ganda (data pertama dipakai)."""
    id_tercatat = set()
    hasil = []

    for buku in data_buku:
        if buku["id"] not in id_tercatat:
            id_tercatat.add(buku["id"])
            hasil.append(buku)

    return hasil


def cari_buku(data_buku, kata_kunci):
    """Kembalikan buku yang judulnya memuat kata kunci."""
    kata_kunci = kata_kunci.lower()
    return [buku for buku in data_buku
            if kata_kunci in buku["judul"].lower()]


def filter_kategori(data_buku, kategori):
    """Kembalikan buku dengan kategori yang dipilih."""
    kategori = kategori.lower()
    return [buku for buku in data_buku
            if buku["kategori"].lower() == kategori]


def hitung_total_stok(data_buku):
    """Kembalikan jumlah seluruh stok buku."""
    total = 0
    for buku in data_buku:
        total += buku["stok"]
    return total


def status_buku(stok):
    """Kembalikan status buku berdasarkan nilai stok."""
    if stok < 0:
        return "Data tidak valid"
    elif stok == 0:
        return "Habis"
    elif stok <= 2:
        return "Hampir habis"
    else:
        return "Tersedia"


def buat_rekap(data_buku, jumlah_data_awal):
    """Kembalikan dictionary berisi rekap untuk disimpan ke JSON."""
    kategori_unik = {buku["kategori"] for buku in data_buku}
    jumlah_per_kategori = {}

    for kategori in sorted(kategori_unik):
        jumlah = 0
        for buku in data_buku:
            if buku["kategori"] == kategori:
                jumlah += 1
        jumlah_per_kategori[kategori] = jumlah

    return {
        "jumlah_data_awal": jumlah_data_awal,
        "jumlah_buku_unik": len(data_buku),
        "jumlah_duplikat": jumlah_data_awal - len(data_buku),
        "total_stok": hitung_total_stok(data_buku),
        "jumlah_per_kategori": jumlah_per_kategori,
    }

