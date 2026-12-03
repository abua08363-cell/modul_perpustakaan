# Mengambil Counter dari modul bawaan Python (collections) untuk menghitung frekuensi kemunculan item.
from collections import Counter

# Mengambil fungsi muat_riwayat dari modul.riwayat untuk membaca data riwayat transaksi.
from modul.riwayat import muat_riwayat

# Mengambil fungsi utilitas untuk membuat kode ID acak dan memformat angka menjadi format Rupiah.
from modul.utils import buat_id_acak, format_rupiah


def tampilkan_laporan() -> None:
    """Mengambil data riwayat transaksi lalu mencetak ringkasan laporan ke terminal."""
    # Memuat seluruh data riwayat transaksi (berupa list berisi dictionary).
    riwayat = muat_riwayat()

    # Membuat kode unik laporan dengan awalan "LAP-".
    kode_laporan = buat_id_acak("LAP-")

    # Mencetak header laporan beserta kode laporannya.
    print(f"\n=== LAPORAN PERPUSTAKAAN ({kode_laporan}) ===")

    # Jika belum ada data riwayat (list kosong), beri tahu pengguna lalu hentikan fungsi lebih awal.
    if not riwayat:
        print("Belum ada data transaksi untuk dilaporkan.")
        return

    # Menghitung frekuensi tiap buku: prioritaskan judul_buku, lalu id_buku, dan fallback ke "-".
    hitung_buku = Counter(
        r.get("judul_buku", r.get("id_buku", "-")) for r in riwayat
    )

    # Mengambil 1 buku dengan kemunculan terbanyak dan membongkar tuple-nya menjadi nama buku & jumlah.
    buku_populer, jumlah_pinjam = hitung_buku.most_common(1)[0]

    # Menjumlahkan seluruh nilai denda (default 0 jika field denda tidak ada) sebagai bilangan bulat.
    total_denda = sum(int(r.get("denda", 0)) for r in riwayat)

    # Menampilkan ringkasan laporan dengan format sejajar di terminal.
    print(f"Total Transaksi : {len(riwayat)}")
    print(f"Buku Terpopuler : {buku_populer} ({jumlah_pinjam}x dipinjam)")
    print(f"Total Denda     : {format_rupiah(total_denda)}")