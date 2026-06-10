#tuple adal struktur data yang mirip dengan list, tetapi bersifat immutable (tidak dapat diubah setelah dibuat). Tuple digunakan untuk menyimpan beberapa item dalam satu variabel, dan elemen-elemennya tidak dapat diubah setelah tuple dibuat. Tuple didefinisikan dengan menggunakan tanda kurung ().

#tuple mirip seperti list hanya saja datanya fix atau tidak bisa diubah seperti pada list

point = (2, 3)
print(point)  # Output: (2, 3)  
print(point[0])  # Output: 2
print(point[1])  # Output: 3

tanggal_lahir = (15, 8, 1990)
print(tanggal_lahir)  # Output: (15, 8, 1990)
print(tanggal_lahir[0])  # Output: 15   
print(tanggal_lahir[1])  # Output: 8
print(tanggal_lahir[2])  # Output: 1990 

#iterasi pada tuple menggunakan for loop, iterasi adalah proses mengulang elemen-elemen dalam tuple satu per satu. Dalam contoh ini, kita menggunakan for loop untuk mencetak setiap elemen dalam tuple tanggal_lahir.
for x in tanggal_lahir: 
    print(x) # Output: 15, 8, 1990 (setiap elemen dicetak pada baris baru)

