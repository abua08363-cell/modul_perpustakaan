# Mengambil fungsi bantu dari modul.utils untuk membaca/menulis JSON dan menentukan path file data.
from modul.utils import baca_json, path_data, simpan_json

# Menentukan lokasi lengkap file riwayat transaksi (data/riwayat.json).
RIWAYAT_PATH = path_data("riwayat.json")


def muat_riwayat() -> list[dict]:
    """Membaca seluruh data riwayat transaksi dari file JSON dan mengembalikannya sebagai list of dict."""
    # Memanggil baca_json untuk mengambil isi file RIWAYAT_PATH.
    return baca_json(RIWAYAT_PATH)


def catat_transaksi(transaksi: dict) -> None:
    """Menambahkan data transaksi baru ke riwayat lalu menyimpannya ke file JSON."""
    # Memuat data riwayat yang sudah ada agar catatan lama tidak tertimpa.
    riwayat = muat_riwayat()

    # Menambahkan dictionary transaksi baru ke akhir list, lalu menyimpan seluruh list ke JSON.
    riwayat.append(transaksi)
    simpan_json(RIWAYAT_PATH, riwayat)


def perbarui_transaksi(id_transaksi: str, data_baru: dict) -> bool:
    """Memperbarui data transaksi tertentu berdasarkan id_transaksi. Mengembalikan True jika berhasil."""
    # Memuat seluruh data riwayat transaksi terlebih dahulu.
    riwayat = muat_riwayat()

    # Mencari transaksi yang memiliki id_transaksi sesuai.
    for item in riwayat:
        # Menggunakan .get() agar aman jika kunci "id_transaksi" tidak ada pada suatu item.
        if item.get("id_transaksi") == id_transaksi:
            # Menimpa/menambah field pada item dengan data terbaru (misalnya status, tanggal_kembali, atau denda).
            item.update(data_baru)

            # Menyimpan perubahan ke file JSON lalu menandakan proses berhasil.
            simpan_json(RIWAYAT_PATH, riwayat)
            return True

    # Mengembalikan False jika id_transaksi tidak ditemukan.
    return False


def tampilkan_riwayat() -> None:
    """Menampilkan seluruh riwayat transaksi dengan format yang mudah dibaca di terminal (CLI)."""
    # Memuat seluruh data riwayat transaksi terbaru.
    riwayat = muat_riwayat()

    # Jika belum ada transaksi (list kosong), beri tahu pengguna lalu hentikan fungsi lebih awal.
    if not riwayat:
        print("Belum ada riwayat transaksi.")
        return

    # Mencetak header dan detail tiap transaksi satu per satu.
    print("\n--- RIWAYAT TRANSAKSI ---")
    for r in riwayat:
        print(
            f"[{r['id_transaksi']}] Anggota: {r['id_anggota']} | Buku: {r['id_buku']} | "
            f"Status: {r['status']} | Pinjam: {r['tanggal_pinjam']} | Tempo: {r['jatuh_tempo']} | "
            f"Denda: Rp{r.get('denda', 0)}"
        )