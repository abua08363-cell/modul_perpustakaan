# Mengambil fungsi bantu dari modul.utils untuk membaca/menulis CSV, membuat ID unik, dan mencari path file data.
from modul.utils import baca_csv, buat_id_acak, path_data, simpan_csv

# Menentukan lokasi file penyimpanan data buku (data/buku.csv).
BUKU_PATH = path_data("buku.csv")

# Mendefinisikan nama kolom wajib pada file buku.csv agar struktur data seragam.
FIELDNAMES = ["id_buku", "judul", "penulis", "stok"]


def muat_buku() -> list[dict[str, str]]:
    """Membaca seluruh data buku dari CSV dan mengembalikannya sebagai list berisi dictionary."""
    # Memanggil baca_csv dengan path dan daftar nama kolom agar setiap baris terbaca sesuai field-nya.
    return baca_csv(BUKU_PATH, FIELDNAMES)


def simpan_buku(daftar_buku: list[dict[str, str]]) -> None:
    """Menyimpan seluruh daftar buku ke file CSV."""
    # Menulis ulang isi buku.csv menggunakan daftar_buku terbaru dan header FIELDNAMES.
    simpan_csv(BUKU_PATH, daftar_buku, FIELDNAMES)


def tambah_buku(judul: str, penulis: str, stok: int) -> dict[str, str]:
    """Menambahkan buku baru ke katalog, menyimpannya ke CSV, lalu mengembalikan data buku baru."""
    # Memuat data buku yang sudah ada agar tidak hilang saat ditambahkan data baru.
    daftar = muat_buku()

    # Menyusun data buku baru:
    # - id_buku dibuat otomatis dengan awalan "BK"
    # - judul & penulis dibersihkan spasi berlebih di awal/akhir dengan .strip()
    # - stok dipastikan minimal 0 (tidak negatif) dengan max(0, stok), lalu diubah ke string agar cocok dengan format CSV
    buku_baru = {
        "id_buku": buat_id_acak("BK"),
        "judul": judul.strip(),
        "penulis": penulis.strip(),
        "stok": str(max(0, stok)),
    }

    # Menambahkan buku_baru ke list, menyimpan perubahan ke file CSV, dan mengembalikannya.
    daftar.append(buku_baru)
    simpan_buku(daftar)
    return buku_baru


def cari_buku(keyword: str) -> list[dict[str, str]]:
    """Mencari buku berdasarkan kata kunci pada id_buku, judul, atau penulis (case-insensitive)."""
    # Merapikan spasi dan mengubah kata kunci menjadi huruf kecil agar pencarian tidak sensitif huruf besar/kecil.
    k = keyword.strip().lower()
    daftar = muat_buku()

    # List comprehension: menyaring buku yang kata kuncinya muncul (substring) di ID buku, judul, atau penulis.
    return [
        b for b in daftar
        if k in b["id_buku"].lower() or k in b["judul"].lower() or k in b["penulis"].lower()
    ]


def lihat_semua_buku() -> None:
    """Menampilkan seluruh daftar buku ke layar terminal (CLI)."""
    daftar = muat_buku()

    # Jika daftar kosong (belum ada buku), tampilkan pesan lalu keluar dari fungsi.
    if not daftar:
        print("Belum ada data buku.")
        return

    # Mencetak judul bagian dan setiap data buku dengan format yang mudah dibaca.
    print("\n--- DAFTAR BUKU ---")
    for b in daftar:
        print(f"[{b['id_buku']}] {b['judul']} - {b['penulis']} (Stok: {b['stok']})")