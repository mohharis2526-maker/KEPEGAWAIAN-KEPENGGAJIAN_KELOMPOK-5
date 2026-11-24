pegawai = []
id_terdaftar = set()
DAFTAR_JABATAN = ("Manager", "Admin", "Staff")

# ini untuk mengubah rupiah ke Rp
def rupiah(angka):
    return "Rp " + f"{angka:,}"

# untuk input data pegawy
def input_id():
    while True:
        id_pegawai = input("Masukkan ID pegawai: ")

        if id_pegawai == "":
            print("ID tidak boleh kosong!")
        elif not id_pegawai.isdigit():
            print("ID hanya boleh berisi angka!")
        elif id_pegawai in id_terdaftar:
            print("ID sudah terdaftar!")
        else:
            return id_pegawai

# ini untuk input nama
def input_nama():
    while True:
        nama = input("Masukkan nama pegawai: ")

        if nama == "" :
            print("Nama tidak boleh kosong!")
        elif not all(huruf.isalpha() for huruf in nama):
            print("Nama hanya boleh berisi huruf dan spasi!")
        else:
            return nama

#ini untuk input jabatan
def input_jabatan():
    while True:
        print("Pilihan jabatan:")
        for jabatan in DAFTAR_JABATAN:
            print("-", jabatan)

        pilihan = input("Masukkan jabatan: ")

        if pilihan in DAFTAR_JABATAN:
            return pilihan
        else:
            print("Jabatan tidak tersedia! Pilih Manager, Admin, atau Staff.")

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


def tambah_pegawai():
    print("\n=== INPUT DATA PEGAWAI ===")

    id_pegawai = input_id()
    nama = input_nama()
    jabatan = input_jabatan()

    gaji_pokok = input_angka("Masukkan gaji pokok: Rp ")
    tunjangan = input_angka("Masukkan tunjangan: Rp ")

    while True:
        potongan = input_angka("Masukkan potongan gaji: Rp ")

        if potongan <= gaji_pokok + tunjangan:
            break
        else:
            print("Potongan tidak boleh melebihi gaji pokok ditambah tunjangan!")

    # ini dictionari ya
    data_baru = {
        "id": id_pegawai,
        "nama": nama,
        "jabatan": jabatan,
        "gaji_pokok": gaji_pokok,
        "tunjangan": tunjangan,
        "potongan": potongan
    }

    # Menambahkan dictionary ke dalam list
    pegawai.append(data_baru)

    # Menambahkan ID ke dalam set
    id_terdaftar.add(id_pegawai)

    print("Data pegawai berhasil ditambahkan!")
    print("Gaji bersih:", rupiah(hitung_gaji_bersih(data_baru)))


def tampilkan_semua_pegawai():
    print("\nDAFTAR SELURUH PEGAWAI")

    if len(pegawai) == 0:
        print("Belum ada data pegawai.")
    else:
        for data in pegawai:

            print("iD Pegawai :", data["id"])
            print("nama       :", data["nama"])
            print("jabatan    :", data["jabatan"])
            print("gaji Bersih:", rupiah(hitung_gaji_bersih(data)))



def tampilkan_slip_gaji():
    print("\nCETAK SLIP GAJI")
    id_cari = input("Masukkan ID pegawai: ")

    for data in pegawai:
        if data["id"] == id_cari:
            print("\n SLIP GAJI")
            print("ID Pegawai  :", data["id"])
            print("Nama        :", data["nama"])
            print("Jabatan     :", data["jabatan"])
            print("Gaji Pokok  :", rupiah(data["gaji_pokok"]))
            print("Tunjangan   :", rupiah(data["tunjangan"]))
            print("Potongan    :", rupiah(data["potongan"]))

            print("Gaji Bersih :", rupiah(hitung_gaji_bersih(data)))
            return

    print("Data pegawai tidak ditemukan!")

def menu_utama():
    while True:
        print("\n")
        print(" SISTEM GAJI DALAM KEPEGAWAIAN ")
        print("1. Input data pegawai")
        print("2. Tampilkan seluruh data pegawai")
        print("3. Tampilkan slip gaji pegawai")
        print("4. Keluar")

        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            tambah_pegawai()
        elif pilihan == "2":
            tampilkan_semua_pegawai()
        elif pilihan == "3":
            tampilkan_slip_gaji()
        elif pilihan == "4":
            print("Terima kasih. Program selesai.")
            break
        else:
            print("Pilihan tidak tersedia! Masukkan angka 1 sampai 4.")
menu_utama()
