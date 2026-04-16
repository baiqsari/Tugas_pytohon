data_tuple = ("apel", "jeruk", "mangga", "pisang")

def tampilkan_tuple():
    print("\nIsi Tuple:", data_tuple)
    print("Jumlah elemen:", len(data_tuple))

def akses_elemen():
    try:
        index = int(input("Masukkan indeks: "))
        if 0 <= index < len(data_tuple):
            print("Elemen:", data_tuple[index])
        else:
            print("Index di luar batas!")
    except ValueError:
        print("Input harus angka!")

def slicing_tuple():
    try:
        start = int(input("Start index: "))
        stop = int(input("Stop index: "))
        print("Hasil slicing:", data_tuple[start:stop])
    except ValueError:
        print("Input tidak valid!")

def gabung_tuple():
    global data_tuple
    tambahan = input("Masukkan elemen tambahan (pisah koma): ")
    tup_baru = tuple(item.strip() for item in tambahan.split(","))
    data_tuple = data_tuple + tup_baru
    print("Hasil penggabungan:", data_tuple)

def ulang_tuple():
    global data_tuple
    data_tuple = ("apel", "jeruk", "mangga", "pisang")
    print("Tuple sudah direset:", data_tuple)

def ubah_tuple():
    global data_tuple
    temp_list = list(data_tuple)

    print("\nIsi saat ini:", temp_list)
    print("1. Tambah data")
    print("2. Ubah data")
    print("3. Hapus data")

    pilihan = input("Pilih: ")

    if pilihan == "1":
        item = input("Masukkan data baru: ")
        temp_list.append(item)

    elif pilihan == "2":
        try:
            i = int(input("Index yang diubah: "))
            if 0 <= i < len(temp_list):
                nilai = input("Nilai baru: ")
                temp_list[i] = nilai
            else:
                print("Index di luar batas!")
        except ValueError:
            print("Input harus angka!")

    elif pilihan == "3":
        try:
            i = int(input("Index yang dihapus: "))
            if 0 <= i < len(temp_list):
                temp_list.pop(i)
            else:
                print("Index di luar batas!")
        except ValueError:
            print("Input harus angka!")

    else:
        print("Pilihan tidak valid!")

    data_tuple = tuple(temp_list)
    print("Tuple baru:", data_tuple)


# Program utama
while True:
    print("\n=== MENU PRAKTIKUM TUPLE ===")
    print("1. Tampilkan Tuple")
    print("2. Akses Elemen")
    print("3. Slicing Tuple")
    print("4. Gabung Tuple")
    print("5. Ulang Tuple")
    print("6. Ubah Tuple (via List)")
    print("7. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        tampilkan_tuple()
    elif pilih == "2":
        akses_elemen()
    elif pilih == "3":
        slicing_tuple()
    elif pilih == "4":
        gabung_tuple()
    elif pilih == "5":
        ulang_tuple()
    elif pilih == "6":
        ubah_tuple()
    elif pilih == "7":
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid!")

    print("\nData terbaru:", data_tuple)