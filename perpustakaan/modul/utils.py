# Mengambil modul bawaan Python untuk operasi CSV, JSON, angka acak, waktu, dan Path modern.
import csv
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

# Menentukan direktori utama proyek (naik dua tingkat dari modul/utils.py: modul -> perpustakaan).
BASE_DIR = Path(__file__).resolve().parent.parent

# Menentukan lokasi folder penyimpanan data (perpustakaan/data).
DATA_DIR = BASE_DIR / "data"


def path_data(nama_file: str) -> str:
    """Memastikan folder data tersedia lalu mengembalikan path lengkap (string) ke file di dalamnya."""
    # Membuat folder data beserta induknya jika belum ada; exist_ok=True mencegah error jika sudah ada.
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    return str(DATA_DIR / nama_file)


def pastikan_folder_data() -> Path:
    """Memastikan folder data tersedia lalu mengembalikan objek Path-nya."""
    # Memastikan direktori data siap dipakai sebelum operasi file dijalankan.
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    return DATA_DIR


def buat_id_acak(prefix: str) -> str:
    """Membuat kode ID dengan awalan prefix diikuti 4 digit angka acak (1000 sampai 9999)."""
    # Menggabungkan awalan prefix dengan angka acak 4 digit inklusif (1000..9999).
    return f"{prefix}{random.randint(1000, 9999)}"


def hitung_jatuh_tempo(tanggal_pinjam: datetime, hari: int = 7) -> datetime:
    """Menghitung tanggal jatuh tempo dengan menambah sejumlah hari (default 7 hari) ke tanggal_pinjam."""
    # Menambahkan selisih waktu dalam satuan hari ke tanggal peminjaman.
    return tanggal_pinjam + timedelta(days=hari)


def format_rupiah(nominal: int) -> str:
    """Mengubah angka nominal menjadi format Rupiah dengan titik sebagai pemisah ribuan."""
    # Memformat ribuan dengan koma lalu menggantinya menjadi titik agar sesuai format Rupiah.
    return f"Rp{nominal:,}".replace(",", ".")


def baca_csv(path: str, fieldnames: list[str]) -> list[dict[str, str]]:
    """Membaca file CSV sebagai list of dict; jika file belum ada, buat file kosong dengan header."""
    file_path = Path(path)

    # Jika file belum ada, buat folder induknya dan tulis file baru berisi header saja.
    if not file_path.exists():
        file_path.parent.mkdir(parents=True, exist_ok=True)
        simpan_csv(str(file_path), [], fieldnames)
        return []

    # Membuka file dengan UTF-8 dan newline="" sesuai rekomendasi modul csv Python.
    with file_path.open(mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        hasil: list[dict[str, str]] = []

        for row in reader:
            # Lewati baris jika ada kolom berlebih (kunci None) atau kunci di luar daftar fieldnames.
            if None in row or any(k not in fieldnames for k in row.keys()):
                continue

            # Rapikan spasi tiap nilai dan ubah nilai None (kurang kolom) menjadi string kosong.
            bersih = {k: (v.strip() if v is not None else "") for k, v in row.items()}

            # Simpan hanya baris yang memiliki minimal satu data terisi.
            if any(bersih.values()):
                hasil.append(bersih)

        return hasil


def simpan_csv(path: str, rows: list[dict], fieldnames: list[str]) -> None:
    """Menulis ulang file CSV dengan header fieldnames dan data dari rows."""
    file_path = Path(path)

    # Pastikan folder tujuan tersedia sebelum menulis file.
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open(mode="w", newline="", encoding="utf-8") as f:
        # Menulis header terlebih dahulu lalu seluruh baris data sesuai urutan fieldnames.
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def baca_json(path: str) -> list[dict]:
    """Membaca file JSON sebagai list of dict; jika belum ada atau rusak, kembalikan list kosong."""
    file_path = Path(path)

    # Jika file belum ada, buat folder induknya dan inisialisasi dengan array JSON kosong ([]).
    if not file_path.exists():
        file_path.parent.mkdir(parents=True, exist_ok=True)
        simpan_json(str(file_path), [])
        return []

    try:
        with file_path.open(mode="r", encoding="utf-8") as f:
            data = json.load(f)

            # Kembalikan list kosong jika struktur JSON bukan list.
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        # Kembalikan list kosong jika file gagal dibaca atau format JSON rusak.
        return []


def simpan_json(path: str, data: list[dict]) -> None:
    """Menyimpan data list of dict ke file JSON dengan format rapi dan karakter Unicode apa adanya."""
    file_path = Path(path)

    # Pastikan folder tujuan tersedia sebelum menyimpan file JSON.
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open(mode="w", encoding="utf-8") as f:
        # Menyimpan JSON dengan indentasi 2 spasi dan menjaga karakter non-ASCII tetap terbaca.
        json.dump(data, f, indent=2, ensure_ascii=False)