# Aplikasi Perpustakaan Mini (CLI)

Proyek tugas kelompok mata kuliah Pemrograman Dasar.

## Fitur Utama
- Kelola buku (tambah, lihat, cari) berbasis `data/buku.csv`
- Kelola anggota berbasis `data/anggota.csv`
- Peminjaman buku dengan jatuh tempo `+7` hari (`datetime`)
- Pengembalian & denda (`Rp1.000/hari` terlambat, minggu dihitung dengan `math.ceil`)
- Riwayat seluruh transaksi disimpan ke `data/riwayat.json`
- Laporan buku terpopuler, total denda, dan ID acak (`random`)

## Cara Menjalankan
```bash
python main.py