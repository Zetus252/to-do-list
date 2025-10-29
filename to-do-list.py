daftar_tugas = []

def tampilkan_menu():
    print("\n=== TO-DO-LIST ===")
    print("1. Lihat semua tugas")
    print("2. Tambahkan tugas")
    print("3. Tandai tugas selesai")
    print("4. Hapus tugas")
    print("5. Keluar")

# Fungsi menampilkan tugas
def tampilkan_tugas():
    global daftar_tugas
    if not daftar_tugas:
        print("Tidak ada tugas")
    else:
        for i, daftar_tugas in enumerate(daftar_tugas):
            status = "Done" if daftar_tugas["selesai"] else "Not yet"
            print(f"{i+1}. {daftar_tugas['judul']} [{status}]")

# Fungsi untuk menambahkan tugas
def tambah_tugas():
    judul = input("Masukkan nama tugas: ")
    daftar_tugas.append({"judul": judul, "selesai": False})
    print("Tugas berhasil ditambahkan.")

# Fungsi tandai tugas selesai
def tandai_selesai():
    tampilkan_tugas()
    try:
        angka = int(input("Nomor tugas yang sudah selesai: "))
        daftar_tugas[angka]["selesai"] = True
        print("Tugas ditandai selesai")
    except:
        print("Tugas tidak valid")

# Fungai menghapus tugas
def hapus_tugas():
    tampilkan_tugas()
    try:
        angka = int(input("Masukkan nomor tugas yang ingin dihapus: "))
        daftar_tugas.pop(angka)
        print("Tugas dihapus.")
    except:
        print("Tugas tidak valid.")

while True:
    tampilkan_menu()
    pilihan = int(input("Masukkan pilihan kamu: "))

    if pilihan == 1:
        tampilkan_tugas()
    elif pilihan == 2:
        tambah_tugas()
    elif pilihan == 3:
        tandai_selesai()
    elif pilihan == 4:
        hapus_tugas()
    elif pilihan == 5:
        print("Keluar dari program")
        break
    else:
        print("Tidak valid")