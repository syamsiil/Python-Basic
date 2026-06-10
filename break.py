#membuat game tebak angka
angka_rahasia = 7
while True:
    tebakan = int(input("tebak angka antara 1 sampai 10: "))
    if tebakan == angka_rahasia:
        print("selamat, tebakanmu benar!")
        break
    else:
        print("tebakanmu salah, coba lagi")