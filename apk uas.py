
daftar_buku = [
    {"judul": "Laskar Pelangi", "penulis": "Andrea Hirata", "views": 10},
    {"judul": "Bumi", "penulis": "Tere Liye", "views": 15},
    {"judul": "Dilan", "penulis": "Pidi Baiq", "views": 8},
    {"judul": "Negeri 5 Menara", "penulis": "Ahmad Fuadi", "views": 12},
    {"judul": "Ronggeng Dukuh Paruk", "penulis": "Ahmad Tohari", "views": 7},
    {"judul": "Perahu Kertas", "penulis": "Dee Lestari", "views": 9},
    {"judul": "Pulang", "penulis": "Tere Liye", "views": 11},
    {"judul": "Hujan", "penulis": "Tere Liye", "views": 6},
    {"judul": "Atomic Habits", "penulis": "James Clear", "views": 14},
    {"judul": "Filosofi Teras", "penulis": "Henry Manampiring", "views": 5}
]

username_admin = "admin"
password_admin = "12345"

daftar_pengguna = []
riwayat_baca = {}
daftar_favorit = {}
daftar_aktivitas = []


def registrasi():
    print("\n=== REGISTRASI AKUN ===")
    nama = input("Masukkan nama: ")
    email = input("Masukkan email: ")
    password = input("Buat password: ")

    if nama == "" or email == "" or password == "":
        print("Semua data harus diisi.")
        return

    for pengguna in daftar_pengguna:
        if pengguna["email"] == email:
            print("Email sudah terdaftar.")
            return

    daftar_pengguna.append({
        "nama": nama,
        "email": email,
        "password": password
    })
    riwayat_baca[email] = []
    daftar_favorit[email] = []
    print("Registrasi berhasil. Silakan login.")


def login():
    print("\n=== LOGIN ===")
    email = input("Masukkan email (admin untuk Admin): ")
    password = input("Masukkan password: ")

    if email == username_admin and password == password_admin:
        print("Login berhasil sebagai Admin.")
        return "admin"

    for pengguna in daftar_pengguna:
        if pengguna["email"] == email and pengguna["password"] == password:
            print("Selamat datang,", pengguna["nama"])
            daftar_aktivitas.append(pengguna["nama"] + " login")
            return email

    print("Email atau password salah.")
    return None


def tampilkan_buku():
    print("\n=== DAFTAR BUKU ===")
    if len(daftar_buku) == 0:
        print("Belum ada buku.")
    else:
        for nomor, buku in enumerate(daftar_buku, start=1):
            print(nomor, buku["judul"], "-", buku["penulis"],
                  "| Dibaca:", buku["views"], "kali")


def cari_buku():
    kata_kunci = input("Masukkan judul atau penulis: ").lower()
    ditemukan = False

    for buku in daftar_buku:
        if kata_kunci in buku["judul"].lower() or kata_kunci in buku["penulis"].lower():
            print("Buku ditemukan:", buku["judul"], "-", buku["penulis"])
            ditemukan = True

    if ditemukan == False:
        print("Buku tidak ditemukan.")


def baca_buku(email):
    judul = input("Masukkan judul buku yang ingin dibaca: ")

    for buku in daftar_buku:
        if buku["judul"].lower() == judul.lower():
            buku["views"] += 1
            riwayat_baca[email].append(buku["judul"])
            daftar_aktivitas.append(email + " membaca " + buku["judul"])
            print("Buku berhasil dibuka!")
            return

    print("Buku tidak ditemukan.")


def tambah_favorit(email):
    judul = input("Masukkan judul buku favorit: ")

    for buku in daftar_buku:
        if buku["judul"].lower() == judul.lower():
            if buku["judul"] not in daftar_favorit[email]:
                daftar_favorit[email].append(buku["judul"])
                daftar_aktivitas.append(email + " menambahkan favorit " + buku["judul"])
                print("Berhasil ditambahkan ke favorit.")
            else:
                print("Buku sudah ada di favorit.")
            return

    print("Buku tidak ditemukan.")


def lihat_favorit(email):
    print("\n=== BUKU FAVORIT ===")
    if len(daftar_favorit[email]) == 0:
        print("Belum ada buku favorit.")
    else:
        for nomor, judul in enumerate(daftar_favorit[email], start=1):
            print(nomor, judul)


def lihat_riwayat(email):
    print("\n=== RIWAYAT MEMBACA ===")
    if len(riwayat_baca[email]) == 0:
        print("Belum ada riwayat membaca.")
    else:
        for nomor, judul in enumerate(riwayat_baca[email], start=1):
            print(nomor, judul)


def kelola_buku():
    while True:
        print("\n=== KELOLA DATA BUKU ===")
        print("1. Lihat buku")
        print("2. Tambah buku")
        print("3. Ubah buku")
        print("4. Hapus buku")
        print("5. Kembali")
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tampilkan_buku()
        elif pilihan == "2":
            judul = input("Judul buku baru: ")
            penulis = input("Nama penulis: ")
            if judul == "" or penulis == "":
                print("Judul dan penulis harus diisi.")
            else:
                daftar_buku.append({"judul": judul, "penulis": penulis, "views": 0})
                print("Buku berhasil ditambahkan.")
        elif pilihan == "3":
            judul_lama = input("Judul buku yang ingin diubah: ")
            ditemukan = False
            for buku in daftar_buku:
                if buku["judul"].lower() == judul_lama.lower():
                    buku["judul"] = input("Judul baru: ")
                    buku["penulis"] = input("Penulis baru: ")
                    print("Data buku berhasil diubah.")
                    ditemukan = True
                    break
            if ditemukan == False:
                print("Buku tidak ditemukan.")
        elif pilihan == "4":
            judul_hapus = input("Judul buku yang ingin dihapus: ")
            ditemukan = False
            for buku in daftar_buku:
                if buku["judul"].lower() == judul_hapus.lower():
                    daftar_buku.remove(buku)
                    print("Buku berhasil dihapus.")
                    ditemukan = True
                    break
            if ditemukan == False:
                print("Buku tidak ditemukan.")
        elif pilihan == "5":
            break
        else:
            print("Pilihan tidak valid.")


def kelola_pengguna():
    print("\n=== DATA PENGGUNA TERDAFTAR ===")
    if len(daftar_pengguna) == 0:
        print("Belum ada pengguna yang mendaftar.")
    else:
        for nomor, pengguna in enumerate(daftar_pengguna, start=1):
            print(nomor, pengguna["nama"], "-", pengguna["email"])


def lihat_laporan():
    print("\n=== LAPORAN BUKU PALING BANYAK DIBACA ===")
    if len(daftar_buku) == 0:
        print("Belum ada data buku.")
    else:
        buku_terurut = daftar_buku.copy()

        for i in range(len(buku_terurut)):
            for j in range(i + 1, len(buku_terurut)):
                if buku_terurut[j]["views"] > buku_terurut[i]["views"]:
                    sementara = buku_terurut[i]
                    buku_terurut[i] = buku_terurut[j]
                    buku_terurut[j] = sementara

        for nomor, buku in enumerate(buku_terurut, start=1):
            print(nomor, buku["judul"], "-", buku["views"], "kali dibaca")


def lihat_aktivitas():
    print("\n=== AKTIVITAS PENGGUNA ===")
    if len(daftar_aktivitas) == 0:
        print("Belum ada aktivitas.")
    else:
        for nomor, aktivitas in enumerate(daftar_aktivitas, start=1):
            print(nomor, aktivitas)


def menu_user(email):
    while True:
        print("\n=== MENU USER ===")
        print("1. Melihat daftar buku")
        print("2. Mencari buku")
        print("3. Membaca buku")
        print("4. Menambahkan buku favorit")
        print("5. Melihat buku favorit")
        print("6. Melihat riwayat membaca")
        print("7. Logout")
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tampilkan_buku()
        elif pilihan == "2":
            cari_buku()
        elif pilihan == "3":
            baca_buku(email)
        elif pilihan == "4":
            tambah_favorit(email)
        elif pilihan == "5":
            lihat_favorit(email)
        elif pilihan == "6":
            lihat_riwayat(email)
        elif pilihan == "7":
            daftar_aktivitas.append(email + " logout")
            print("Logout berhasil.")
            break
        else:
            print("Pilihan tidak valid.")


def menu_admin():
    while True:
        print("\n=== MENU ADMIN ===")
        print("1. Kelola data buku")
        print("2. Kelola data pengguna")
        print("3. Melihat laporan buku")
        print("4. Melihat aktivitas pengguna")
        print("5. Logout")
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            kelola_buku()
        elif pilihan == "2":
            kelola_pengguna()
        elif pilihan == "3":
            lihat_laporan()
        elif pilihan == "4":
            lihat_aktivitas()
        elif pilihan == "5":
            print("Admin logout.")
            break
        else:
            print("Pilihan tidak valid.")


def main():
    while True:
        print("\n================================")
        print("      PERPUSTAKAAN DIGITAL")
        print("================================")
        print("1. Registrasi akun")
        print("2. Login")
        print("3. Keluar")
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            registrasi()
        elif pilihan == "2":
            peran = login()
            if peran == "admin":
                menu_admin()
            elif peran != None:
                menu_user(peran)
        elif pilihan == "3":
            print("Terima kasih telah menggunakan Perpustakaan Digital.")
            break
        else:
            print("Pilihan tidak valid.")


main()
