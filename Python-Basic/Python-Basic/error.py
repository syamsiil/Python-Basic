print("=== KALKULATOR SEDERHANA ===")

try: 
    angka1 = int(input("Angka pertama: "))
    angka2 = int(input("Angka kedua: " ))
    hasil = angka1 / angka2
    print("Hasil = ", hasil)
    

except:
    print("Terjadi error dalam perhitungan")


#how to handle spesific error
try: 
    a = int(input("Angka a: "))
    b = int(input("Angka b: " ))
    hasil = a / b
    print("Hasil = ", hasil)
    
except ValueError: 
    print("Mohon masukkan angka yang valid")
except ZeroDivisionError:
    print("Tidak bisa dibagi dengan 0")
except:
    print("Terjadi kesalahan yang lain")


#Try except else
#else dijalankan ketika tidak ada error
try:
    angka = int(input("Masukkan Angka: "))
except ValueError:
    print("Masukkan angka yang valid!")

else:
    if angka > 0:
        print(f"Angka {angka} adalah angka positif")
    elif angka < 0:
        print(f"Angka {angka} adalah angka negatif")
    else:
        print("Angka 0")


#Try except finally
#finally dijalankan jika inigin melakukan sesuatu baik terjadi error ataupun tidak
try:
    number = int(input("Please input the number: "))
except ValueError:
    print("Input tidak valid!")

finally: 
    print("=== PROGRAM SELESAI ===")