#dictionary adalah struktur data yang menyimpan pasangan kunci-nilai (key-value pairs). Setiap elemen dalam dictionary terdiri dari sebuah kunci (key) dan nilai (value) yang terkait dengan kunci tersebut. Dictionary didefinisikan dengan menggunakan tanda kurung kurawal {}.

#dictionary dengan data
mahasiswa = {
    "nama": "Alice",    
    "umur": 20,
    "jurusan": "Informatika"
}

print(mahasiswa)  # Output: {'nama': 'Alice', 'umur': 20, 'jurusan': 'Informatika'}
print(mahasiswa["nama"])  # Output: Alice
print(mahasiswa["umur"])  # Output: 20
print(mahasiswa["jurusan"])  # Output: Informatika

#mengubah nilai dalam dictionary
mahasiswa["umur"] = 21
print(mahasiswa)  # Output: {'nama': 'Alice', 'umur': 21, 'jurusan': 'Informatika'}

#menambahkan pasangan kunci-nilai baru ke dalam dictionary
mahasiswa["alamat"] = "Jl. Merdeka No. 123" #alamat adalah kunci baru dan "Jl. Merdeka No. 123" adalah nilai yang terkait dengan kunci tersebut
print(mahasiswa)  # Output: {'nama': 'Alice', 'umur': 21, 'jurusan': 'Informatika', 'alamat': 'Jl. Merdeka No. 123'}

#menghapus pasangan kunci-nilai dari dictionary
del mahasiswa["jurusan"] #del digunakan untuk menghapus pasangan kunci-nilai berdasarkan kunci
print(mahasiswa)  # Output: {'nama': 'Alice', 'umur': 21, 'alamat': 'Jl. Merdeka No. 123'}

#mengiterasi keys dan values dalam dictionary
for key in mahasiswa:  
    print(key) # Output: nama, umur, alamat (setiap kunci dicetak pada baris baru), yang di print hanya key nya saja

#mengiterasi key dan value
for key in mahasiswa:
    print(key, mahasiswa[key]) #output 

#atau
for key, value in mahasiswa.items():
    print(key, "=", value)

