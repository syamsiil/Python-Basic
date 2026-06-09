#mencetak angka ganjil dari 1 sampai 10
for i in range(10):
    if i % 2 == 0: #jika genap
        continue #lewati, lanjut ke angka berikutnya
    print("ganjil",i) #hanya mencetak angka ganjil, karena angka genap dilewati dengan continue
       