# Mengimpor fungsi-fungsi utama dari setiap submodul di dalam paket 'modul'.
from modul.anggota import lihat_semua_anggota, tambah_anggota
from modul.buku import cari_buku, lihat_semua_buku, tambah_buku
from modul.laporan import tampilkan_laporan
from modul.riwayat import tampilkan_riwayat
from modul.transaksi import kembalikan_buku, pinjam_buku
from modul.utils import format_rupiah, pastikan_folder_data


def input_int(pesan: str) -> int:
    """Meminta input angka bulat dari pengguna dan mengulang hingga input valid."""
    # Loop tanpa batas sampai pengguna memasukkan teks yang bisa diubah menjadi integer.
    while True:
        try:
            # .strip() menghapus spasi berlebih sebelum dikonversi ke int.
            return int(input(pesan).strip())
        except ValueError:
            # Jika input bukan angka (misalnya huruf atau simbol), tampilkan pesan dan ulangi loop.
            print("Masukkan angka yang valid.")


def menu_kelola_buku() -> None:
    """Menampilkan submenu pengelolaan buku (lihat, tambah, cari) secara berulang hingga dipilih 0."""
    while True:
        print("\n[Kelola Buku] 1. Lihat | 2. Tambah | 3. Cari | 0. Kembali")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            # Memanggil fungsi dari modul.buku untuk menampilkan seluruh daftar buku.
            lihat_semua_buku()
        elif pilih == "2":
            # Mengambil input pengguna lalu memanggil tambah_buku(); stok divalidasi dengan input_int().
            judul = input("Judul buku: ")
            penulis = input("Penulis: ")
            stok = input_int("Jumlah stok: ")
            buku = tambah_buku(judul, penulis, stok)
            print(f"Buku ditambahkan: {buku['id_buku']} - {buku['judul']}")
        elif pilih == "3":
            # Mencari buku berdasarkan kata kunci lalu menampilkan daftar hasil atau pesan jika kosong.
            kata = input("Masukkan kata kunci (judul/penulis/ID): ")
            hasil = cari_buku(kata)
            if not hasil:
                print("Buku tidak ditemukan.")
            else:
                for b in hasil:
                    print(f"[{b['id_buku']}] {b['judul']} - {b['penulis']} (Stok: {b['stok']})")
        elif pilih == "0":
            # Keluar dari submenu kelola buku kembali ke menu utama.
            break
        else:
            print("Pilihan tidak valid.")


def menu_kelola_anggota() -> None:
    """Menampilkan submenu pengelolaan anggota (lihat, tambah) secara berulang hingga dipilih 0."""
    while True:
        print("\n[Kelola Anggota] 1. Lihat | 2. Tambah | 0. Kembali")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            lihat_semua_anggota()
        elif pilih == "2":
            nama = input("Nama anggota: ")
            kelas = input("Kelas (Reguler Sore/Hybrid/dll): ")
            agt = tambah_anggota(nama, kelas)
            print(f"Anggota ditambahkan: {agt['id_anggota']} - {agt['nama']}")
        elif pilih == "0":
            # Keluar dari submenu kelola anggota kembali ke menu utama.
            break
        else:
            print("Pilihan tidak valid.")


def main() -> None:
    """Menjalankan alur utama aplikasi CLI perpustakaan."""
    # Memastikan folder penyimpanan data (folder 'data') sudah siap sejak awal program berjalan.
    pastikan_folder_data()

    # Loop utama aplikasi agar menu terus tampil setelah satu aksi selesai, sampai pengguna memilih '0'.
    while True:
        print("\n=== APLIKASI PERPUSTAKAAN MINI (CLI) ===")
        print("1. Kelola Buku")
        print("2. Kelola Anggota")
        print("3. Peminjaman")
        print("4. Pengembalian & Denda")
        print("5. Riwayat Transaksi")
        print("6. Laporan")
        print("0. Keluar")

        # Mengambil pilihan menu dan membersihkan spasi di awal/akhir input.
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            menu_kelola_buku()
        elif pilihan == "2":
            menu_kelola_anggota()
        elif pilihan == "3":
            # Proses peminjaman buku: cetak ringkasan hanya jika pinjam_buku() mengembalikan data (tidak None).
            id_agt = input("ID Anggota: ")
            id_bk = input("ID Buku: ")
            trx = pinjam_buku(id_agt, id_bk)
            if trx:
                print(
                    f"Peminjaman berhasil! ID: {trx['id_transaksi']} | "
                    f"Jatuh tempo: {trx['jatuh_tempo']}"
                )
        elif pilihan == "4":
            # Proses pengembalian buku & perhitungan denda; nominal denda diformat ke Rupiah.
            id_trx = input("ID Transaksi: ")
            hasil = kembalikan_buku(id_trx)
            if hasil:
                print(
                    f"Pengembalian berhasil! Terlambat: {hasil['hari_terlambat']} hari "
                    f"({hasil['minggu_terlambat']} minggu) | "
                    f"Denda: {format_rupiah(hasil['denda'])}"
                )
        elif pilihan == "5":
            tampilkan_riwayat()
        elif pilihan == "6":
            tampilkan_laporan()
        elif pilihan == "0":
            # Menghentikan loop utama dan mengakhiri program.
            print("Program selesai. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid.")


# Menjalankan main() hanya ketika main.py dijalankan secara langsung sebagai skrip utama.
if __name__ == "__main__":
    main()