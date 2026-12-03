# Mengambil modul bawaan Python: math (pembulatan), os & sys (pengaturan path), serta datetime (tanggal & waktu).
import math
import os
import sys
from datetime import datetime

# Menentukan path folder root 'perpustakaan' (naik satu tingkat dari lokasi file modul ini).
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Menambahkan ROOT_DIR ke sys.path agar 'from modul...' tetap berhasil saat file ini dijalankan langsung.
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

# Mengimpor fungsi-fungsi lintas modul yang dibutuhkan untuk alur transaksi.
from modul.anggota import cari_anggota
from modul.buku import muat_buku, simpan_buku
from modul.riwayat import catat_transaksi, muat_riwayat, perbarui_transaksi
from modul.utils import buat_id_acak, hitung_jatuh_tempo

# Tarif denda keterlambatan per hari dalam Rupiah.
TARIF_DENDA_PER_HARI = 1000


def hitung_denda(tanggal_jatuh_tempo: datetime, tanggal_kembali: datetime) -> dict:
    """Menghitung selisih hari keterlambatan, jumlah minggu terlambat, dan nominal denda."""
    # Menghitung selisih hari kalender (mengabaikan jam/menit dengan .date()).
    selisih_hari = (tanggal_kembali.date() - tanggal_jatuh_tempo.date()).days

    # Membatasi minimal 0 agar hari keterlambatan tidak bernilai negatif.
    hari_terlambat = max(0, selisih_hari)

    # Menghitung nominal denda berdasarkan hari terlambat dikali tarif harian.
    denda = hari_terlambat * TARIF_DENDA_PER_HARI

    # Membulatkan ke atas jumlah minggu terlambat (0 jika tidak terlambat).
    minggu_terlambat = math.ceil(hari_terlambat / 7) if hari_terlambat > 0 else 0

    return {
        "hari_terlambat": hari_terlambat,
        "minggu_terlambat": minggu_terlambat,
        "denda": denda,
    }


def pinjam_buku(id_anggota: str, id_buku: str) -> dict | None:
    """Memproses peminjaman buku: validasi anggota & buku, kurangi stok, lalu catat transaksi."""
    # Validasi keberadaan anggota terlebih dahulu.
    anggota = cari_anggota(id_anggota)
    if not anggota:
        print("ID anggota tidak ditemukan.")
        return None

    # Cari buku berdasarkan id_buku (tidak sensitif huruf besar/kecil dan spasi di ujung).
    buku_list = muat_buku()
    target_buku = next(
        (b for b in buku_list if b["id_buku"].lower() == id_buku.strip().lower()),
        None,
    )
    if not target_buku:
        print("ID buku tidak ditemukan.")
        return None

    # Pastikan stok buku tersedia sebelum dipinjamkan.
    stok_saat_ini = int(target_buku["stok"])
    if stok_saat_ini <= 0:
        print("Stok buku sedang habis.")
        return None

    # Kurangi stok sebanyak 1 lalu simpan perubahan ke file CSV.
    target_buku["stok"] = str(stok_saat_ini - 1)
    simpan_buku(buku_list)

    # Tentukan tanggal pinjam hari ini dan tanggal jatuh tempo (+7 hari).
    sekarang = datetime.now()
    jatuh_tempo = hitung_jatuh_tempo(sekarang, hari=7)

    # Susun data transaksi baru dengan status awal "DIPINJAM".
    transaksi = {
        "id_transaksi": buat_id_acak("TRX"),
        "id_anggota": anggota["id_anggota"],
        "id_buku": target_buku["id_buku"],
        "judul_buku": target_buku["judul"],
        "tanggal_pinjam": sekarang.strftime("%Y-%m-%d"),
        "jatuh_tempo": jatuh_tempo.strftime("%Y-%m-%d"),
        "tanggal_kembali": None,
        "status": "DIPINJAM",
        "hari_terlambat": 0,
        "minggu_terlambat": 0,
        "denda": 0,
    }

    # Simpan transaksi ke riwayat lalu kembalikan datanya.
    catat_transaksi(transaksi)
    return transaksi


def kembalikan_buku(id_transaksi: str) -> dict | None:
    """Memproses pengembalian buku: validasi transaksi, hitung denda, tambah stok, dan update riwayat."""
    # Cari data transaksi berdasarkan id_transaksi.
    riwayat = muat_riwayat()
    trx = next((r for r in riwayat if r["id_transaksi"] == id_transaksi.strip()), None)
    if not trx:
        print("ID transaksi tidak ditemukan.")
        return None

    # Cegah pemrosesan ulang jika transaksi sudah berstatus "DIKEMBALIKAN".
    if trx["status"] == "DIKEMBALIKAN":
        print("Transaksi ini sudah dikembalikan.")
        return None

    # Hitung keterlambatan dan denda berdasarkan tanggal jatuh tempo vs tanggal kembali saat ini.
    sekarang = datetime.now()
    tgl_tempo = datetime.strptime(trx["jatuh_tempo"], "%Y-%m-%d")
    info_denda = hitung_denda(tgl_tempo, sekarang)

    # Kembalikan stok buku (+1) lalu simpan ke file CSV.
    buku_list = muat_buku()
    for b in buku_list:
        if b["id_buku"] == trx["id_buku"]:
            b["stok"] = str(int(b["stok"]) + 1)
            break
    simpan_buku(buku_list)

    # Siapkan field yang diperbarui setelah buku dikembalikan.
    data_update = {
        "tanggal_kembali": sekarang.strftime("%Y-%m-%d"),
        "status": "DIKEMBALIKAN",
        "hari_terlambat": info_denda["hari_terlambat"],
        "minggu_terlambat": info_denda["minggu_terlambat"],
        "denda": info_denda["denda"],
    }

    # Perbarui data di penyimpanan riwayat dan sinkronkan dictionary trx sebelum dikembalikan.
    perbarui_transaksi(trx["id_transaksi"], data_update)
    trx.update(data_update)
    return trx


# Hanya berjalan jika transaksi.py dijalankan langsung (bukan saat di-import).
if __name__ == "__main__":
    print("Modul transaksi siap digunakan. Jalankan 'python main.py' dari folder perpustakaan.")