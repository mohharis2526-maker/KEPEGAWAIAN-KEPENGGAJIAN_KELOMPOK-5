pegawai = [
    {
        "id": "0001",
        "nama": "Andi Saputra",
        "jabatan": "Manager",
        "gaji_pokok": 5000000,
        "tunjangan": 1000000,
        "potongan": 200000
    },
    {
        "id": "0002",
        "nama": "Budi Santoso",
        "jabatan": "Admin",
        "gaji_pokok": 3500000,
        "tunjangan": 500000,
        "potongan": 100000
    },
    {
        "id": "0003",
        "nama": "Citra Lestari",
        "jabatan": "Staff",
        "gaji_pokok": 3000000,
        "tunjangan": 400000,
        "potongan": 50000
    }
]
# ini untuk akun dan pasword nya untuk login
akun = {
    "admin": {
        "password": "admin123",
        "role": "admin"
    },
    "staf1": {
        "password": "staf123",
        "role": "staf",
        "id": "0001"
    },
    "staf2": {
        "password": "staf123",
        "role": "staf",
        "id": "0002"
    },
    "staf3": {
        "password": "staf123",
        "role": "staf",
        "id": "0003"
    }
}

id_terdaftar = set()

DAFTAR_JABATAN = ("Manager", "Admin", "Staff")

for data in pegawai:
    id_terdaftar.add(data["id"])


# ganti ke rupiah
def rupiah(angka):
    return "Rp " + f"{angka:,}"


# ini login ya
def login():
    print("\n   LOGIN SISTEM   ")

    while True:
        username = input("Username: ")
        password = input("Password: ")

        if username == "":
            print("Username tidak boleh kosong!")

        elif password == "":
            print("Password tidak boleh kosong!")

        elif username in akun and akun[username]["password"] == password:
            print("\nLogin berhasil!")

            if akun[username]["role"] == "admin":
                print("Login sebagai Admin")
            else:
                print("Login sebagai Staf")

            return akun[username]

        else:
            print("Username atau password salah!")


def input_id():
    while True:
        id_pegawai = input("Masukkan ID pegawai (4 angka): ")

        if id_pegawai == "":
            print("ID tidak boleh kosong!")

        elif not id_pegawai.isdigit():
            print("ID hanya boleh berisi angka!")

        elif len(id_pegawai) != 4:
            print("ID harus terdiri dari 4 angka!")

        elif id_pegawai in id_terdaftar:
            print("ID sudah terdaftar!")

        else:
            return id_pegawai


def input_nama():
    while True:
        nama = input("Masukkan nama pegawai: ")

        if nama == "" or nama.isspace():
            print("Nama tidak boleh kosong!")

        elif not all(huruf.isalpha() or huruf.isspace() for huruf in nama):
            print("Nama hanya boleh berisi huruf dan spasi!")

        else:
            return nama


def input_jabatan():
    while True:
        print("Pilihan jabatan:")

        for jabatan in DAFTAR_JABATAN:
            print("-", jabatan)

        pilihan = input("Masukkan jabatan: ")

        if pilihan in DAFTAR_JABATAN:
            return pilihan

        else:
            print("Jabatan tidak tersedia!")


def input_angka(pesan):
    while True:
        try:
            angka = int(input(pesan))
            if angka < 0:
                print("Angka tidak boleh negatif!")
            else:
                return angka
        except ValueError:
            print("Input harus berupa angka bulat!")


def hitung_gaji_bersih(data):
    return data["gaji_pokok"] + data["tunjangan"] - data["potongan"]


def validasi_gaji(jabatan, gaji_pokok, tunjangan, potongan):
    gaji_bersih = gaji_pokok + tunjangan - potongan

    if jabatan == "Staff" and gaji_bersih >= 3500000:
        print("Gaji bersih Staff harus di bawah Rp3.500.000!")
        return False

    elif jabatan == "Admin" and gaji_bersih >= 5000000:
        print("Gaji bersih Admin harus di bawah Rp5.000.000!")
        return False

    elif jabatan == "Manager" and gaji_bersih > 50000000:
        print("Gaji bersih Manager maksimal Rp50.000.000!")
        return False

    return True


def input_gaji(jabatan):
    while True:
        gaji_pokok = input_angka("Masukkan gaji pokok: Rp ")
        tunjangan = input_angka("Masukkan tunjangan: Rp ")

        while True:
            potongan = input_angka("Masukkan potongan gaji: Rp ")

            if potongan <= gaji_pokok + tunjangan:
                break

            else:
                print("Potongan tidak boleh melebihi total gaji!")

        if validasi_gaji(jabatan, gaji_pokok, tunjangan, potongan):
            return gaji_pokok, tunjangan, potongan



def tambah_pegawai():
    print("\n=== TAMBAH DATA KARYAWAN ===")

    id_pegawai = input_id()
    nama = input_nama()
    jabatan = input_jabatan()

    gaji_pokok, tunjangan, potongan = input_gaji(jabatan)

    data_baru = {
        "id": id_pegawai,
        "nama": nama,
        "jabatan": jabatan,
        "gaji_pokok": gaji_pokok,
        "tunjangan": tunjangan,
        "potongan": potongan
    }

    pegawai.append(data_baru)
    id_terdaftar.add(id_pegawai)

    print("Data karyawan berhasil ditambahkan!")


def tampilkan_semua_pegawai():
    print("\n DAFTAR SELURUH KARYAWAN ")

    if len(pegawai) == 0:
        print("Belum ada data karyawan!")

    else:
        for data in pegawai:
            print("------------------------------")
            print("ID Pegawai  :", data["id"])
            print("Nama        :", data["nama"])
            print("Jabatan     :", data["jabatan"])
            print("Gaji Bersih :", rupiah(hitung_gaji_bersih(data)))


def ubah_pegawai():
    print("\n===UBAH DATA KARYAWAN===")

    id_cari = input("Masukkan ID karyawan: ")

    if len(id_cari) != 4 or not id_cari.isdigit():
        print("ID harus terdiri dari 4 angka!")
        return

    for data in pegawai:
        if data["id"] == id_cari:

            print("Data karyawan ditemukan!")
            print("Nama lama:", data["nama"])

            nama_baru = input_nama()
            jabatan_baru = input_jabatan()

            gaji_pokok, tunjangan, potongan = input_gaji(jabatan_baru)

            data["nama"] = nama_baru
            data["jabatan"] = jabatan_baru
            data["gaji_pokok"] = gaji_pokok
            data["tunjangan"] = tunjangan
            data["potongan"] = potongan

            print("Data karyawan berhasil diubah!")
            return

    print("Data karyawan tidak ditemukan!")


def hapus_pegawai():
    print("\n=== HAPUS DATA KARYAWAN ===")

    id_cari = input("Masukkan ID karyawan: ")

    if len(id_cari) != 4 or not id_cari.isdigit():
        print("ID harus terdiri dari 4 angka!")
        return

    for data in pegawai:
        if data["id"] == id_cari:

            print("Nama:", data["nama"])

            konfirmasi = input("Yakin ingin menghapus? (y/n): ")

            if konfirmasi.lower() == "y":
                pegawai.remove(data)
                id_terdaftar.remove(id_cari)
                print("Data karyawan berhasil dihapus!")
            elif konfirmasi.lower() == "n":
                print("Penghapusan dibatalkan!")
            else:
                print("Konfirmasi tidak valid!")
            return
    print("Data karyawan tidak ditemukan!")


def tampilkan_slip_gaji():
    print("\n=== CETAK SLIP GAJI ===")

    id_cari = input("Masukkan ID karyawan: ")

    if len(id_cari) != 4 or not id_cari.isdigit():
        print("ID harus terdiri dari 4 angka!")
        return

    for data in pegawai:
        if data["id"] == id_cari:

            print("\n========== SLIP GAJI ==========")
            print("ID Pegawai  :", data["id"])
            print("Nama        :", data["nama"])
            print("Jabatan     :", data["jabatan"])
            print("-------------------------------")
            print("Gaji Pokok  :", rupiah(data["gaji_pokok"]))
            print("Tunjangan   :", rupiah(data["tunjangan"]))
            print("Potongan    :", rupiah(data["potongan"]))
            print("-------------------------------")
            print("Gaji Bersih :", rupiah(hitung_gaji_bersih(data)))
            print("===============================")
            return

    print("Data karyawan tidak ditemukan!")


def data_saya(id_pegawai):
    print("\n=== DATA KARYAWAN SAYA ===")

    for data in pegawai:
        if data["id"] == id_pegawai:

            print("ID Pegawai  :", data["id"])
            print("Nama        :", data["nama"])
            print("Jabatan     :", data["jabatan"])
            print("Gaji Bersih :", rupiah(hitung_gaji_bersih(data)))
            return

    print("Data karyawan tidak ditemukan!")

def slip_gaji_saya(id_pegawai):
    print("\n=== SLIP GAJI SAYA ===")

    for data in pegawai:
        if data["id"] == id_pegawai:

            print("\n========== SLIP GAJI ==========")
            print("ID Pegawai  :", data["id"])
            print("Nama        :", data["nama"])
            print("Jabatan     :", data["jabatan"])
            print("-------------------------------")
            print("Gaji Pokok  :", rupiah(data["gaji_pokok"]))
            print("Tunjangan   :", rupiah(data["tunjangan"]))
            print("Potongan    :", rupiah(data["potongan"]))
            print("-------------------------------")
            print("Gaji Bersih :", rupiah(hitung_gaji_bersih(data)))
            print("===============================")
            return

    print("Data karyawan tidak ditemukan!")



def menu_admin():
    while True:
        print("\n===== MENU ADMIN =====")
        print("1. Tambah karyawan")
        print("2. Tampilkan seluruh karyawan")
        print("3. Ubah data karyawan")
        print("4. Hapus karyawan")
        print("5. Cetak slip gaji")
        print("6. Logout")

        pilihan = input("Pilih menu (1-6): ")

        if pilihan == "1":
            tambah_pegawai()

        elif pilihan == "2":
            tampilkan_semua_pegawai()

        elif pilihan == "3":
            ubah_pegawai()

        elif pilihan == "4":
            hapus_pegawai()

        elif pilihan == "5":
            tampilkan_slip_gaji()

        elif pilihan == "6":
            print("Berhasil logout!")
            break

        else:
            print("Pilihan tidak tersedia!")


def menu_staf(id_pegawai):
    while True:
        print("\n===== MENU STAF =====")
        print("1. Lihat data saya")
        print("2. Lihat slip gaji saya")
        print("3. Logout")

        pilihan = input("Pilih menu (1-3): ")

        if pilihan == "1":
            data_saya(id_pegawai)

        elif pilihan == "2":
            slip_gaji_saya(id_pegawai)

        elif pilihan == "3":
            print("Berhasil logout!")
            break

        else:
            print("Pilihan tidak tersedia!")


def menu_utama():
    while True:
        pengguna = login()

        if pengguna["role"] == "admin":
            menu_admin()

        elif pengguna["role"] == "staf":
            menu_staf(pengguna["id"])

menu_utama()
