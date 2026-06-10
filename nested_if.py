#nested if adalah if yang berada di dalam if lain. Nested if digunakan untuk memeriksa beberapa kondisi secara berurutan. Berikut adalah contoh penggunaan nested if:

username = input("Username: ")
password = input("Password: ")

if username == "admin":
    if password == "admin123":
        print("Login berhasil!")
        print("Selamat datang, admin!")

    else:
        print("Password salah!")
else:
    print("Username tidak ditemukan!")