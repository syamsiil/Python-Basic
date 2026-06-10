#set adalah kumpulan data yang tidak berurutan dan tidak memiliki elemen duplikat, set ditulis dengan kurung kurawal {} atau fungsi set(). set memastikan data di dalam nya unik dan tidak ada yang duplikat

buah = {"apel", "jeruk", "pisang"}

#menambah elemen
buah.add("mangga")
buah.add("mangga")

print(buah)

#menghapus elemen
buah.remove("jeruk")
print(buah)

#menampilkan elemen
for e in buah:
    print(e) #ditampilkan data di garis yang baru setiap datanya


