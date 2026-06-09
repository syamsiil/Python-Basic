#mencari huruf dalam kata
kata = input("masukkan kata: ")
huruf_dicari = input("masukkan huruf yang ingin dicari: ")

for huruf in kata:
    if huruf == huruf_dicari:
        print("huruf", huruf_dicari, "ditemukan dalam kata", kata)
        break
else:
    print("huruf", huruf_dicari, "tidak ditemukan dalam kata", kata)