"""
a = 5
b = 3

# Penjumlahan
hasil_penjumlahan = a + b
print("Hasil penjumlahan:", hasil_penjumlahan)
# Pengurangan
hasil_pengurangan = a - b
print("Hasil pengurangan:", hasil_pengurangan)
# Perkalian
hasil_perkalian = a * b
print("Hasil perkalian:", hasil_perkalian)
# Pembagian
hasil_pembagian = a / b 
print("Hasil pembagian:", hasil_pembagian)
# Modulus
hasil_modulus = a % b
print("Hasil modulus:", hasil_modulus)
# Eksponen
hasil_eksponen = a ** b artinya a dipangkatkan dengan b
print("Hasil eksponen:", hasil_eksponen)

"""

#operator assignment adalah operator yang digunakan untuk memberikan nilai pada variabel. Berikut adalah beberapa contoh penggunaan operator assignment:
"""
x = 10
print("Nilai awal x:", x)
x += 5  # x = x + 5
print("Nilai x setelah penjumlahan:", x)
x -= 3  # x = x - 3
print("Nilai x setelah pengurangan:", x)
x *= 2  # x = x * 2
print("Nilai x setelah perkalian:", x)
x /= 4  # x = x / 4
print("Nilai x setelah pembagian:", x)
"""

#operator perbandingan adalah operator yang digunakan untuk membandingkan dua nilai. Berikut adalah beberapa contoh penggunaan operator perbandingan:
"""
a = 5
b = 3   
print("a == b:", a == b)  # False a sama dengan b
print("a != b:", a != b)  # True a tidak sama dengan b  
print("a > b:", a > b)    # True a lebih besar dari b
print("a < b:", a < b)    # False a lebih kecil dari b  
print("a >= b:", a >= b)  # True a lebih besar atau sama dengan b
print("a <= b:", a <= b)  # False a lebih kecil atau sama dengan b  

nama1 = "Syamsi"
nama2 = "ali"
nama3 = "Syamsi"
print("nama1 == nama2:", nama1 == nama2)  # False nama1 tidak sama dengan nama2
print("nama1 == nama3:", nama1 == nama3)  # True nama1 sama dengan nama3    

"""

#operator logika adalah operator yang digunakan untuk menggabungkan beberapa kondisi. Berikut adalah beberapa contoh penggunaan operator logika:
"""
umur = 25
print("Apakah umur lebih besar dari 18?", umur > 18)  # True
print("Apakah umur kurang dari 30?", umur < 30)  # True 
print("Apakah umur lebih besar dari 18 DAN kurang dari 30?", umur > 18 and umur < 30)  # True
print("Apakah umur lebih besar dari 30 ATAU kurang dari 18?", umur > 30 or umur < 18)  # False

hari = "Senin"
print("Apakah hari adalah Senin?", hari == "Senin")  # True 
print( hari == "Selasa" or hari == "Senin" )  # True

aktif = True
print("Apakah pengguna aktif?", aktif)  # True      
print (not aktif)  # False
"""

#operator string adalah operator yang digunakan untuk memanipulasi string. Berikut adalah beberapa contoh penggunaan operator string:
"""
nama_depan = "john"
nama_belakang = "doe"
nama_lengkap = nama_depan + " " + nama_belakang
print("Nama lengkap:", nama_lengkap)  # John doe

kata = "hello"
print (kata * 3)  # hellohellohello

garis = "-" 
print (garis * 10)  # ----------

kalimat = "Python is great!"
print ("Python" in kalimat)  # True
print ("Java" in kalimat)  # False  
print ("is" in kalimat)  # True
print ("are" in kalimat)  # False   
"""

#operator prioritas adalah aturan yang menentukan urutan evaluasi operator dalam sebuah ekspresi. Berikut adalah beberapa contoh penggunaan operator prioritas:
"""
from ast import operator


urutan prioritas operator dalam Python adalah sebagai berikut:
1. Operator dalam tanda kurung ()           
2. Operator eksponen **
3. Operator perkalian *, pembagian /, dan modulus %         
4. Operator penjumlahan + dan pengurangan -
5. Operator perbandingan <, <=, >, >=, ==, !=
6. Operator logika not
7. Operator logika and
8. Operator logika or
Berikut adalah contoh penggunaan operator prioritas:
a = 5
b = 3       
hasil = a + b * 2

"""
