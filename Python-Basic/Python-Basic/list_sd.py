""""

daftar_kosong = []
print(daftar_kosong)

angka = [1, 2, 3, 4, 5]
print(angka)

nama = ["Alice", "Bob", "Charlie"]
print(nama)

campuran = [1, "Hello", 3.14, True]
print(campuran)

"""

#mengakses elemen dalam list
buah = ["apel", "jeruk", "pisang", "mangga"]
print(buah[0])  # Output: apel
print(buah[1])  # Output: jeruk
print(buah[2])  # Output: pisang
print(buah[-1])  # Output: mangga (elemen terakhir)

#mengubah elemen dalam list
warna = ["merah", "hijau", "biru"]
print(warna)  # Output: ['merah', 'hijau', 'biru']
warna[1] = "kuning"
print(warna)  # Output: ['merah', 'kuning', 'biru']

#menambahkan elemen ke dalam list
buah = ["apel", "jeruk"]
buah.append("pisang") # append() digunakan untuk menambahkan elemen ke akhir list
print(buah)  # Output: ['apel', 'jeruk', 'pisang']
buah.insert(1, "mangga") # insert() digunakan untuk menambahkan elemen pada posisi tertentu menggunakan indeks
print(buah)  # Output: ['apel', 'mangga', 'jeruk', 'pisang'] 

buah.remove("jeruk") # remove() digunakan untuk menghapus elemen berdasarkan nilai
print(buah)  # Output: ['apel', 'mangga', 'pisang']
del buah[0] # del digunakan untuk menghapus elemen berdasarkan indeks   
print(buah)  # Output: ['mangga', 'pisang']
buah.pop() # pop() digunakan untuk menghapus elemen terakhir dan mengembalikan nilainya
print(buah)  # Output: ['mangga']

buah = ["apel", "jeruk", "pisang", "mangga"] #len() digunakan untuk menghitung jumlah elemen dalam list
print(len(buah))  # Output: 4

#gabungan list
list1 = [1, 2, 3]
print(list1)  # Output: [1, 2, 3]
list2 = [4, 5, 6]
print(list2)  # Output: [4, 5, 6]
gabungan = list1 + list2
print(gabungan)  # Output: [1, 2, 3, 4, 5, 6]

#perulangan pada list
banyak_buah = ["apel", "jeruk", "pisang"]
for buah in banyak_buah:
    print(buah) # Output: apel, jeruk, pisang (setiap buah dicetak pada baris baru)

for i in range(len(banyak_buah)): # range() digunakan untuk menghasilkan urutan angka, dalam hal ini digunakan untuk mengakses indeks list
    print(banyak_buah[i]) # Output: apel, jeruk, pisang (setiap buah dicetak pada baris baru)

if "apel" in banyak_buah: # operator in digunakan untuk memeriksa apakah suatu elemen ada dalam list
    print("Apel ada dalam daftar buah.") # Output: Apel ada dalam daftar buah.
else:
    print("Apel tidak ada dalam daftar buah.")  




