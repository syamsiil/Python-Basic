#mencari password dengan batas percobaan
password_benar = "Syamsiil30"
percobaan = 0
max_percobaan = 3

while percobaan < max_percobaan:
    password_input = input("masukkan password: ")
    percobaan += 1

    if password_input == password_benar:
        print("password benar, selamat datang!")
        break
    else:
        print("password salah, coba lagi", max_percobaan - percobaan, "percobaan tersisa")

else:
    print("maaf, percobaan sudah habis. akses ditolak.")