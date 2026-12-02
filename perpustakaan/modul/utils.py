# Mengambil modul bawaan Python untuk operasi CSV, JSON, sistem/path, angka acak, waktu, dan Path modern.
import csv
import json
import os
import random
from datetime import datetime, timedelta
from pathlib import Path

# Menentukan direktori utama proyek (naik 2 tingkat dari modul/utils.py: modul -> perpustakaan).
BASE_DIR = Path(__file__).resolve().parent.parent

# Menentukan lokasi folder penyimpanan data (perpustakaan/data).
DATA_DIR = BASE_DIR / "data"


def path_data(nama_file: str) -> str:
    """Memastikan folder data tersedia lalu mengembalikan path lengkap (string) ke file di dalamnya."""
    # parents=True membuat folder induk jika belum ada; exist_ok=True agar tidak error jika folder sudah ada.
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    return str(DATA_DIR / nama_file)


def pastikan_folder_data() -> Path:
    """Memastikan folder data tersedia lalu mengembalikan objek Path-nya."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    return DATA_DIR


def buat_id_acak(prefix: str) -> str:
    """Membuat kode ID dengan awalan prefix diikuti 4 digit angka acak (1000 sampai 9999)."""
    # random.randint(1000, 9999) menghasilkan bilangan bulat acak inklusif di rentang 1000..9999.
    return f"{prefix}{random.randint(1000, 9999)}"


def hitung_jatuh_tempo(tanggal_pinjam: datetime, hari: int = 7) -> datetime:
    """Menghitung tanggal jatuh tempo dengan menambah sejumlah hari (default 7 hari) ke tanggal_pinjam."""
    # timedelta(days=hari) merepresentasikan selisih waktu dalam satuan hari.
    return tanggal_pinjam + timedelta(days=hari)


def format_rupiah(nominal: int) -> str:
    """Mengubah angka nominal menjadi format Rupiah dengan titik sebagai pemisah ribuan."""
    # f"{nominal:,}" memberi koma sebagai pemisah ribuan (misal 15000 -> "15,000"),
    # lalu .replace(",", ".") mengubah koma menjadi titik (misal "Rp15.000").
    return f"Rp{nominal:,}".replace(",", ".")


def baca_csv(path: str, fieldnames: list[str]) -> list[dict[str, str]]:
    """Membaca file CSV sebagai list of dict; jika file belum ada, buat file kosong dengan header."""
    file_path = Path(path)

    # Jika file CSV belum ada, buat folder induknya dan inisialisasi file baru berisi header saja.
    if not file_path.exists():
        file_path.parent.mkdir(parents=True, exist_ok=True)
        simpan_csv(str(file_path), [], fieldnames)
        return []

    # Membuka file dengan encoding UTF-8 dan newline="" sesuai anjuran modul csv di Python.
    with file_path.open(mode="r", newline="", encoding="utf-8") as f:
        # csv.DictReader membaca setiap baris menjadi dict berdasarkan baris header pertama.
        reader = csv.DictReader(f)
        hasil: list[dict[str, str]] = []

        for row in reader:
            # Lewati baris jika ada kolom berlebih (kunci None) atau ada kunci yang tidak terdaftar di fieldnames.
            if None in row or any(k not in fieldnames for k in row.keys()):
                continue

            # Membersihkan spasi di awal/akhir setiap nilai; jika None (kurang kolom), ubah jadi string kosong "".
            bersih = {k: (v.strip() if v is not None else "") for k, v in row.items()}

            # Hanya masukkan baris yang tidak sepenuhnya kosong (minimal ada satu nilai terisi).
            if any(bersih.values()):
                hasil.append(bersih)

        return hasil


def simpan_csv(path: str, rows: list[dict], fieldnames: list[str]) -> None:
    """Menulis ulang file CSV dengan header fieldnames dan data dari rows."""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open(mode="w", newline="", encoding="utf-8") as f:
        # DictWriter menulis dict ke kolom sesuai urutan fieldnames.
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def baca_json(path: str) -> list[dict]:
    """Membaca file JSON sebagai list of dict; jika belum ada atau rusak, kembalikan list kosong."""
    file_path = Path(path)

    # Jika file JSON belum ada, buat folder induknya dan tulis array kosong [] agar struktur valid.
    if not file_path.exists():
        file_path.parent.mkdir(parents=True, exist_ok=True)
        simpan_json(str(file_path), [])
        return []

    try:
        with file_path.open(mode="r", encoding="utf-8") as f:
            data = json.load(f)
            # Pastikan data bertipe list; jika bukan list (misal objek/dict tunggal), kembalikan [].
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        # Jika file tidak ditemukan atau isi JSON rusak/tidak valid, kembalikan [] agar aplikasi tidak crash.
        return []


def simpan_json(path: str, data: list[dict]) -> None:
    """Menyimpan data list of dict ke file JSON dengan format rapi dan karakter Unicode apa adanya."""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open(mode="w", encoding="utf-8") as f:
        # indent=2 merapikan format JSON; ensure_ascii=False menjaga karakter non-ASCII tetap terbaca langsung.
        json.dump(data, f, indent=2, ensure_ascii=False)