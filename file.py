"""
print("=== SIMPAN DATA NILAI ===")

file = open("nilai_siswa.txt","w")

while True:
    nama =  input("Masukkan nama siswa (enter untuk selesai): ")
    if nama =="":
     break

    nilai = input("Masukkan nilai siswa: ")

    #tuliskan ke file
    file.write(nama + "," + nilai + "\n")
    print("Data", nama.upper(), "berhasil disimpan")

file.close()
print("Semua data berhasil disimpan ke nilai_siswa.txt")
print("===  PROGRAM SELESAI ===")

"""

#Menampikan data (Read)
"""
print("=== MENAMPILAKN DATA NILAI")

file = open("nilai_siswa.txt", "r")

for line in file:
    data = line.strip().split(",")
    print(data[0], ":", data[1])

file.close()

print("=== SELESAI ===")

"""


#With (direkomendasikan), agar tidak perlu memakai function close, karena kemungkinan lupa untuk close func file nya, otomatis ditutup oleh with
# print("MENAPILKAN DATA NILAI")

# with open("nilai_siswa.txt", "r") as file:
#     for line in file:
#         data = line.strip().split(",")
#         print(data[0],":",data[1])

# print("SELESAI")

#Handling error
print("MENAPILKAN DATA NILAI")

try: 
    with open("nilai_siswa3.txt", "r") as file:
        for line in file:
            data = line.strip().split(",")
            print(data[0], ":", data[1])
except FileNotFoundError:
    print("File tidak ditemukan")

print("SELESAI")

