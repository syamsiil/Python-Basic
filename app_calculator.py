def app_penjumlahan():
    print("OPERASI PENJUMLAHAN")
    try:
        angka1 = int(input("Angka1= "))
        angka2 = int(input("Angka2= "))
        hasil = angka1 + angka2
        print("Hasil penjumlahan= ", hasil)
    except ValueError:
        print("Error: Masukkan angka yang valid!")
    input("Enter untuk melanjutkan")

def app_pengurangan():
    print("OPERASI PENGURANGAN")
    try:
        angka1 = int(input("Angka1= "))
        angka2 = int(input("Angka2= "))
        hasil = angka1 - angka2
        print("Hasil pengurangan= ", hasil)
    except ValueError:
        print("Error: Masukkan angka yang valid!")
    input("Enter untuk melanjutkan")

def app_perkalian():
    print("OPERASI PERKALIAN")
    try:
        angka1 = int(input("Angka1= "))
        angka2 = int(input("Angka2= "))
        hasil = angka1 * angka2
        print("Hasil perkalian= ", hasil)
    except ValueError:
        print("Error: Masukkan angka yang valid!")
    input("Enter untuk melanjutkan")

def app_pembagian():
    print("OPERASI PEMBAGIAN")
    try:
        angka1 = int(input("Angka1= "))
        angka2 = int(input("Angka2= "))
        if angka2 == 0:
            print("Tidak bisa membagi dengan angka 0!")
        else:
            hasil = angka1 / angka2
            print("Hasil pembagian= ", hasil)
    except ValueError:
        print("Error: Masukkan angka yang valid!")
    input("Enter untuk melanjutkan")


#buat menu nya
def app_menu():
    while True:
        print("==PROGRAM KALKULATOR SEDERHANA==")
        print("1. Penjumlahan")
        print("2. Pengurangan")
        print("3. Perkalian")
        print("4. Pembagian")
        print("5. Keluar")

        try: 
            pilihan = int(input("Pilihan: "))

            if pilihan == 1:
                app_penjumlahan()
            elif pilihan == 2:
                app_pengurangan()
            elif pilihan == 3:
                app_perkalian()
            elif pilihan == 4:
                app_pembagian()
            elif pilihan == 5:
                print ("==SAMPAI JUMPA==")
                break
            else:
                print("Pilihan tidak tersedia, pilih dari 1 - 5")
        
        except ValueError:
            print("Error: Masukkan angka yang valid!")


app_menu()