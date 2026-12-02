# Mengambil Counter dari modul bawaan Python (collections) untuk menghitung frekuensi kemunculan item.
from collections import Counter

# Mengambil fungsi muat_riwayat dari modul.riwayat untuk membaca data riwayat transaksi.
from modul.riwayat import muat_riwayat

# Mengambil fungsi utilitas untuk membuat kode ID acak dan memformat angka menjadi format Rupiah.
from modul.utils import buat_id_acak, format_rupiah


def tampilkan_laporan() -> None:
    """Mengambil data riwayat transaksi lalu mencetak ringkasan laporan ke terminal."""
    # Memuat seluruh data riwayat transaksi (umumnya berupa list of dict).
    riwayat = muat_riwayat()

    # Membuat kode unik laporan dengan awalan "LAP-".
    kode_laporan = buat_id_acak("LAP-")

    # Mencetak header laporan beserta kode laporannya.
    print(f"\n=== LAPORAN PERPUSTAKAAN ({kode_laporan}) ===")

    # Jika belum ada data riwayat (list kosong), tampilkan pesan lalu hentikan fungsi lebih awal.
    if not riwayat:
        print("Belum ada data transaksi untuk dilaporkan.")
        return

    # Menghitung berapa kali tiap buku muncul di riwayat:
    # ambil "judul_buku" jika ada, jika tidak ada ambil "id_buku", dan jika keduanya tidak ada pakai "-".
    hitung_buku = Counter(r.get("judul_buku", r.get("id_buku", "-")) for r in riwayat)

    # Mengambil 1 item dengan jumlah kemunculan terbanyak -> mengembalikan list 1 tuple [(nama_buku, jumlah)],
    # lalu indeks [0] membongkarnya menjadi variabel buku_populer dan jumlah_pinjam.
    buku_populer, jumlah_pinjam = hitung_buku.most_common(1)[0]

    # Menjumlahkan seluruh nilai "denda" pada setiap data riwayat:
    # r.get("denda", 0) mengambil denda (default 0 jika tidak ada), int(...) mengubahnya ke bilangan bulat,
    # lalu sum(...) menjumlahkan semuanya.
    total_denda = sum(int(r.get("denda", 0)) for r in riwayat)

    # Menampilkan hasil perhitungan laporan dengan format sejajar di layar terminal.
    print(f"Total Transaksi : {len(riwayat)}")
    print(f"Buku Terpopuler : {buku_populer} ({jumlah_pinjam}x dipinjam)")
    print(f"Total Denda     : {format_rupiah(total_denda)}")