# Mengambil fungsi utilitas dari modul.utils untuk baca/tulis CSV, membuat ID, dan menentukan lokasi file data.
from modul.utils import baca_csv, buat_id_acak, path_data, simpan_csv

# Menentukan path lengkap ke file data/anggota.csv menggunakan helper path_data.
ANGGOTA_PATH = path_data("anggota.csv")

# Daftar nama kolom (header) wajib pada file anggota.csv agar struktur datanya konsisten.
FIELDNAMES = ["id_anggota", "nama", "kelas"]


def muat_anggota() -> list[dict[str, str]]:
    """Membaca seluruh data anggota dari file CSV dan mengembalikannya sebagai list of dict."""
    # Memanggil baca_csv dengan path dan FIELDNAMES agar tiap baris terbaca sesuai kolomnya.
    return baca_csv(ANGGOTA_PATH, FIELDNAMES)


def simpan_anggota(daftar_anggota: list[dict[str, str]]) -> None:
    """Menyimpan seluruh daftar data anggota ke file CSV."""
    # Menulis ulang isi file CSV dengan daftar anggota terbaru beserta header FIELDNAMES.
    simpan_csv(ANGGOTA_PATH, daftar_anggota, FIELDNAMES)


def tambah_anggota(nama: str, kelas: str) -> dict[str, str]:
    """Menambahkan anggota baru, menyimpannya ke CSV, lalu mengembalikan data anggota yang dibuat."""
    # Mengambil data anggota yang sudah ada agar tidak tertimpa.
    daftar = muat_anggota()

    # Menyusun record anggota baru: ID otomatis diawali 'AGT', sedangkan nama & kelas dirapikan spasi awalnya/akhirnya.
    anggota_baru = {
        "id_anggota": buat_id_acak("AGT"),
        "nama": nama.strip(),
        "kelas": kelas.strip(),
    }

    # Memasukkan data anggota baru ke dalam list, menyimpan ke file, lalu mengembalikannya ke pemanggil.
    daftar.append(anggota_baru)
    simpan_anggota(daftar)
    return anggota_baru


def cari_anggota(id_anggota: str) -> dict[str, str] | None:
    """Mencari satu anggota berdasarkan id_anggota (tidak sensitif huruf besar/kecil)."""
    # Melakukan iterasi pada setiap dictionary anggota hasil muat_anggota().
    for a in muat_anggota():
        # .strip().lower() menyeragamkan input dan data agar 'agt01' cocok dengan 'AGT01'.
        if a["id_anggota"].lower() == id_anggota.strip().lower():
            return a
    # Mengembalikan None jika ID yang dicari tidak ditemukan.
    return None


def lihat_semua_anggota() -> None:
    """Menampilkan seluruh daftar anggota ke terminal (CLI)."""
    # Memuat seluruh data anggota terbaru dari CSV.
    daftar = muat_anggota()

    # Jika list kosong (belum ada data atau file kosong), beri pesan lalu hentikan fungsi lebih awal.
    if not daftar:
        print("Belum ada data anggota.")
        return

    # Mencetak header dan tiap baris data anggota dengan format rapi di terminal.
    print("\n--- DAFTAR ANGGOTA ---")
    for a in daftar:
        print(f"[{a['id_anggota']}] {a['nama']} ({a['kelas']})")