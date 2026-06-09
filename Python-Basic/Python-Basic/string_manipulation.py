"""
nama="Syamsi"
umur=27

pesan= "nama saya " + nama + ", umur saya " + str(umur) + " tahun."
print(pesan)
print (len(nama)) #len untuk menghitung jumlah karakter dalam sebuah string
print (len(pesan))

"""

#String indexing adalah teknik untuk mengakses karakter tertentu dalam sebuah string dengan menggunakan indeks. Indeks dimulai dari 0 untuk karakter pertama, 1 untuk karakter kedua, dan seterusnya. Berikut adalah beberapa contoh penggunaan string indexing:
"""
Nama = "python"
print(Nama[0])  # Mengakses karakter pertama
print(Nama[1])  # Mengakses karakter kedua
print(Nama[-1]) # Mengakses karakter terakhir
print (Nama[-2]) # Mengakses karakter kedua dari belakang
print (Nama[0:3]) # Mengakses karakter dari indeks 0 hingga 2

"""

#string slicing adalah teknik untuk mengambil sebagian dari string dengan menggunakan indeks. Berikut adalah beberapa contoh penggunaan string slicing:
"""
Nama = "python"
print(Nama[0:3]) # pyt Mengakses karakter dari indeks 0 hingga 2
print(Nama[2:5]) # tho Mengakses karakter dari indeks 2 hingga 4
print(Nama[1:4]) # yth Mengakses karakter dari indeks 1 hingga 3

Nama = "python"
print(Nama[:3]) # pyt Mengakses karakter dari indeks 0 hingga 2
print(Nama[2:]) # thon Mengakses karakter dari indeks 2 hingga akhir
print(Nama[:]) # python Mengakses seluruh karakter

"""

#String methods adalah fungsi bawaan yang dapat digunakan untuk memanipulasi string. Berikut adalah beberapa contoh penggunaan string methods:
"""
nama = "Syamsi"

print(nama.upper()) # Mengubah semua karakter menjadi huruf besar
print(nama.lower()) # Mengubah semua karakter menjadi huruf kecil
print(nama.capitalize()) # Mengubah karakter pertama menjadi huruf besar dan sisanya menjadi huruf kecil
print(nama.title()) # Mengubah karakter pertama dari setiap kata menjadi huruf besar
print(nama.strip()) # Menghapus spasi di awal dan akhir string
print(nama.replace("a", "o")) # Mengganti semua kemunculan karakter "a" dengan "o"
print(nama.split()) # Memisahkan string menjadi daftar kata berdasarkan spasi
print(nama.find("m")) # Mencari indeks pertama dari karakter "m"
print(nama.count("s")) # Menghitung jumlah kemunculan karakter "s"

"""

#String escaping adalah teknik untuk menyisipkan karakter khusus dalam string dengan menggunakan tanda backslash (\). Berikut adalah beberapa contoh penggunaan string escaping:
"""
kalimat = "Saya sedang belajar \"Python\"."
print(kalimat)
kalimat = 'It\'s a nice day.'
print(kalimat)
kalimat = "Baris pertama\nBaris kedua"
print(kalimat)
kalimat = "Kolom 1\tKolom 2"
print(kalimat)
kalimat = "C:\\Users\\Syamsi\\Documents"
print(kalimat)
kalimat = "Nama saya adalah \\Syamsi\\."
print(kalimat)
kalimat = "Saya sedang belajar \"Python\".\nIt's a nice day.\nKolom 1\tKolom 2\nC:\\Users\\Syamsi\\Documents"
print(kalimat)
"""

#String interpolation atau f-string adalah cara yang lebih modern dan efisien untuk menggabungkan string dengan variabel. Dengan menggunakan f-string, kita dapat menyisipkan nilai variabel langsung ke dalam string dengan menggunakan tanda kurung kurawal {}.
"""
nama = "Syamsi"
umur = 27
pesan = f"Nama saya {nama}, umur saya {umur} tahun."
print(pesan)    
"""

#f-string with expressions adalah fitur yang memungkinkan kita untuk menyisipkan ekspresi atau perhitungan langsung ke dalam f-string. Berikut adalah beberapa contoh penggunaan f-string dengan ekspresi:

harga = 100
jumlah = 5
total = f"Total harga: {harga * jumlah}"
print(total)

nama = "John doe"
pesan = f"Nama lengkap: {nama.upper()}"
print(pesan)


