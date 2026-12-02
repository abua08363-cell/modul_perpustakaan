# Mengambil modul bawaan Python: math (pembulatan), os & sys (pengaturan path), serta datetime (tanggal & waktu).
import math
import os
import sys
from datetime import datetime

# Menentukan path folder root 'perpustakaan' (naik satu tingkat dari lokasi file modul ini).
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# Menambahkan ROOT_DIR ke sys.path jika belum ada, agar 'from modul...' tetap berhasil
# saat file transaksi.py dijalankan langsung dari terminal.
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

# Mengimpor fungsi-fungsi lintas modul yang dibutuhkan oleh alur transaksi.
from modul.anggota import cari_anggota
from modul.buku import muat_buku, simpan_buku
from modul.riwayat import catat_transaksi, muat_riwayat, perbarui_transaksi
from modul.utils import buat_id_acak, hitung_jatuh_tempo

# Tarif denda keterlambatan per hari dalam Rupiah.
TARIF_DENDA_PER_HARI = 1000


def hitung_denda(tanggal_jatuh_tempo: datetime, tanggal_kembali: datetime) -> dict:
    """Menghitung selisih hari keterlambatan, jumlah minggu terlambat, dan nominal denda."""
    # Menghitung selisih hari kalender (mengabaikan jam/menit dengan .date()).
    # Bernilai positif jika dikembalikan melewati jatuh tempo, negatif/0 jika tepat waktu atau lebih awal.
    selisih_hari = (tanggal_kembali.date() - tanggal_jatuh_tempo.date()).days

    # Membatasi nilai minimal keterlambatan menjadi 0 agar tidak menghasilkan hari keterlambatan negatif.
    hari_terlambat = max(0, selisih_hari)

    # Menghitung total denda berdasarkan jumlah hari terlambat dikali tarif harian.
    denda = hari_terlambat * TARIF_DENDA_PER_HARI

    # Membulatkan ke atas (ceil) jumlah minggu terlambat (misal 1-7 hari = 1 minggu, 8 hari = 2 minggu);
    # jika tidak terlambat (0 hari), hasilnya 0.
    minggu_terlambat = math.ceil(hari_terlambat / 7) if hari_terlambat > 0 else 0

    return {
        "hari_terlambat": hari_terlambat,
        "minggu_terlambat": minggu_terlambat,
        "denda": denda,
    }


def pinjam_buku(id_anggota: str, id_buku: str) -> dict | None:
    """Memproses peminjaman buku: validasi anggota & buku, kurangi stok, lalu catat transaksi."""
    # 1. Validasi keberadaan anggota.
    anggota = cari_anggota(id_anggota)
    if not anggota:
        print("ID anggota tidak ditemukan.")
        return None

    # 2. Cari buku berdasarkan id_buku (abaikan spasi dan huruf besar/kecil).
    buku_list = muat_buku()
    target_buku = next((b for b in buku_list if b["id_buku"].lower() == id_buku.strip().lower()), None)
    if not target_buku:
        print("ID buku tidak ditemukan.")
        return None

    # 3. Cek ketersediaan stok buku (diubah ke int karena data CSV bertipe str).
    stok_saat_ini = int(target_buku["stok"])
    if stok_saat_ini <= 0:
        print("Stok buku sedang habis.")
        return None

    # 4. Kurangi stok sebanyak 1 dan simpan perubahan ke buku.csv.
    target_buku["stok"] = str(stok_saat_ini - 1)
    simpan_buku(buku_list)

    # 5. Tentukan tanggal pinjam (saat ini) dan tanggal jatuh tempo (+7 hari).
    sekarang = datetime.now()
    jatuh_tempo = hitung_jatuh_tempo(sekarang, hari=7)

    # 6. Susun data transaksi baru dengan status awal "DIPINJAM" dan denda 0.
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

    # 7. Simpan transaksi ke riwayat.json dan kembalikan dictionary transaksi.
    catat_transaksi(transaksi)
    return transaksi


def kembalikan_buku(id_transaksi: str) -> dict | None:
    """Memproses pengembalian buku: validasi transaksi, hitung denda, tambah stok, dan update riwayat."""
    # 1. Cari transaksi berdasarkan id_transaksi (default None jika tidak ditemukan).
    riwayat = muat_riwayat()
    trx = next((r for r in riwayat if r["id_transaksi"] == id_transaksi.strip()), None)
    if not trx:
        print("ID transaksi tidak ditemukan.")
        return None

    # 2. Cegah pengembalian ganda jika status transaksi sudah "DIKEMBALIKAN".
    if trx["status"] == "DIKEMBALIKAN":
        print("Transaksi ini sudah dikembalikan.")
        return None

    # 3. Ambil tanggal kembali saat ini, ubah string jatuh_tempo menjadi objek datetime, lalu hitung denda.
    sekarang = datetime.now()
    tgl_tempo = datetime.strptime(trx["jatuh_tempo"], "%Y-%m-%d")
    info_denda = hitung_denda(tgl_tempo, sekarang)

    # 4. Tambahkan kembali stok buku (+1) pada data buku yang sesuai, lalu simpan ke buku.csv.
    buku_list = muat_buku()
    for b in buku_list:
        if b["id_buku"] == trx["id_buku"]:
            b["stok"] = str(int(b["stok"]) + 1)
            break
    simpan_buku(buku_list)

    # 5. Siapkan data pembaruan status, tanggal kembali, serta informasi keterlambatan & denda.
    data_update = {
        "tanggal_kembali": sekarang.strftime("%Y-%m-%d"),
        "status": "DIKEMBALIKAN",
        "hari_terlambat": info_denda["hari_terlambat"],
        "minggu_terlambat": info_denda["minggu_terlambat"],
        "denda": info_denda["denda"],
    }

    # 6. Simpan pembaruan ke riwayat.json dan perbarui dictionary trx di memori sebelum dikembalikan.
    perbarui_transaksi(trx["id_transaksi"], data_update)
    trx.update(data_update)
    return trx


# Blok ini hanya dijalankan jika transaksi.py dieksekusi langsung (bukan saat di-import oleh main.py).
if __name__ == "__main__":
    print("Modul transaksi siap digunakan. Jalankan 'python main.py' dari folder perpustakaan.")