#membuat tabel perkalian 1 sampai 5 menggunakan nested loop
print ("tabel perkalian 1 sampai 5:")
for i in range(1, 6):
    for j in range(1, 6):
        hasil = i * j
        print(i, "x", j, "=", hasil)
    print("-----")
  