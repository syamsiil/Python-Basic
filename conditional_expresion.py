angka = int(input("masukkan angka: "))
#dengan if else biasa
if angka > 0:
    hasil = "angka positif"
else:
    hasil = "angka negatif"

#dengan conditional expression
hasil = "angka positif" if angka > 0 else "angka negatif"
print("angka yang dimasukkan adalah", hasil)