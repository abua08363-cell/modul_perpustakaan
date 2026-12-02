# Mengambil fungsi bantu dari modul.utils untuk membaca/menulis JSON dan menentukan path file data.
from modul.utils import baca_json, path_data, simpan_json

# Menentukan lokasi lengkap file riwayat transaksi (data/riwayat.json).
RIWAYAT_PATH = path_data("riwayat.json")


def muat_riwayat() -> list[dict]:
    """Membaca seluruh data riwayat transaksi dari file JSON dan mengembalikannya sebagai list of dict."""
    # Memanggil baca_json untuk mengambil isi RIWAYAT_PATH.
    return baca_json(RIWAYAT_PATH)


def catat_transaksi(transaksi: dict) -> None:
    """Menambahkan data transaksi baru ke riwayat lalu menyimpannya ke file JSON."""
    # Memuat data riwayat yang sudah ada agar data lama tidak tertimpa.
    riwayat = muat_riwayat()

    # Menambahkan dictionary transaksi baru ke akhir list, lalu menyimpan seluruh list ke riwayat.json.
    riwayat.append(transaksi)
    simpan_json(RIWAYAT_PATH, riwayat)


def perbarui_transaksi(id_transaksi: str, data_baru: dict) -> bool:
    """Memperbarui data transaksi tertentu berdasarkan id_transaksi. Mengembalikan True jika berhasil."""
    riwayat = muat_riwayat()

    # Mencari transaksi yang memiliki id_transaksi sesuai.
    for item in riwayat:
        # item.get("id_transaksi") aman dipakai meski kunci "id_transaksi" tidak ada pada suatu item.
        if item.get("id_transaksi") == id_transaksi:
            # Memperbarui/menimpa field pada item dengan pasangan key-value dari data_baru
            # (misalnya mengubah status menjadi "dikembalikan" dan mengisi tanggal_kembali serta denda).
            item.update(data_baru)
            simpan_json(RIWAYAT_PATH, riwayat)
            return True

    # Mengembalikan False jika id_transaksi tidak ditemukan di dalam riwayat.
    return False


def tampilkan_riwayat() -> None:
    """Menampilkan seluruh riwayat transaksi dengan format yang mudah dibaca di terminal (CLI)."""
    riwayat = muat_riwayat()

    # Jika belum ada transaksi (list kosong), beri pesan lalu hentikan fungsi lebih awal.
    if not riwayat:
        print("Belum ada riwayat transaksi.")
        return

    # Mencetak judul bagian dan detail tiap transaksi satu per satu.
    print("\n--- RIWAYAT TRANSAKSI ---")
    for r in riwayat:
        print(
            f"[{r['id_transaksi']}] Anggota: {r['id_anggota']} | Buku: {r['id_buku']} | "
            f"Status: {r['status']} | Pinjam: {r['tanggal_pinjam']} | Tempo: {r['jatuh_tempo']} | "
            f"Denda: Rp{r.get('denda', 0)}"
        )