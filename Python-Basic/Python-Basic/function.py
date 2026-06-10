#penulisan function itu snake_case dan huruf kecil semua
"""
def nama_function():
    #kode yang akan dijalankan
    print("hello dari function!")

#memanggil function
nama_function()
nama_function()
nama_function()

"""

#function dengan parameter
def sapa_nama(nama):
    print("hallo", nama)
    print("senang bertemu dengan anda!")

sapa_nama("syamsi")

def luas_persegi_panjang(panjang,lebar):
    luas = panjang * lebar
    print("luasnya adalah: ", luas)

luas_persegi_panjang(5,4)
luas_persegi_panjang(6,5)

def hitung_luas_lingkaran(radius):
    pi = 3.14
    luas = pi * radius *radius

    return luas

luas_1 = hitung_luas_lingkaran(5)
luas_2 = hitung_luas_lingkaran(10)

print("Luas lingkaran dengan radius 5: ", luas_1)
print("Luas lingkaran dengan radius 10: ", luas_2)
print("total luas: ", luas_1 + luas_2)

#default parameter, harus dibelakang parameter biasa, ditulis dengan tambahkan sama dengan "=" diikuti nilai awalnya
def sapa(nama, sapaan="hallo"):
    print(sapaan, nama)

sapa("Alice") #output: hallo Alice , menggunakan default
sapa("Adam", "Hi") #output: Hi Adam
sapa("John", "Hey") #output Hey John


#keyword argument
#argumen adalah nilai yang kita kirim ke parameter function ketika kita memanggil function
def perkenalan(nama, umur, kota):
    print("Nama: ", nama)
    print("Umur: ", umur)
    print("Asal: ", kota)
    print("---")

#positional arguments (urutannya harus sesuai)
perkenalan("Alice", 25, "Jakarta")

#menggunakan keyword argument jika ingin tidak berurutan, harus spesifik
perkenalan(kota="Bandung", nama="Violet", umur= 25)
perkenalan(umur=27, kota="Bali", nama="Turah")

#contoh lagi
def buat_profil(nama, umur, kota="Jakarta", pekerjaan="belum bekerja"):
    print(f"=== PROFIL {nama.upper()} ===")
    print(f"Umur = {umur} tahun")
    print(f"Kota = {kota}")
    print(f"Pekerjaan: {pekerjaan}")
    print("===============")

buat_profil("Adam", 22) #menggunakan default
buat_profil("Riki", 23, kota="Banten")
buat_profil("Erico", 24, pekerjaan="Developer")


#Local variabel
#atau variabel yang ada di dalam function tidak bisa dipanggil di luar function

def fungsi_test():
    x=10
    print("nilai dari X adalah: ", x)

fungsi_test()
#print(x) #tidak bisa atau akan error


#Global variable
#kita tidak bisa mengubah variable global di dalam funtion kecuali gunakan kata kunci global di dalam functionnya
nama_global = "Alice" #Global variable

def tampilkan_nama():
    print("Nama: ", nama_global) #bisa mengakses global variable

def ubah_nama():
    global nama_global
    nama_global = "Adam" #mengubah global variable

tampilkan_nama() #Alice
ubah_nama() # Adam
tampilkan_nama() #Adam


#Parameter Dinamis
#Kita bisa menambahkan tanda * sebelum nama parameter untuk memeberi tahu bahwa itu adalah parameter dinamis berupa list, 
#atau bisa gunakan tanda ** sebelum nama paremeter untuk memberi tahu bahwa itu adalah parameter berupa dictionary

def cetak_list(*list):
    for item in list:
        print(item)

cetak_list(1,2,3,4,5)

def cetak_dictionary(**dict):
    for key, value in dict.items():
        print(f"{key}: {value}")

cetak_dictionary(nama="Alice", umur=25, kota="Jakarta")
