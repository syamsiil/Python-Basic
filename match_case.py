#match case adalah fitur baru yang diperkenalkan di Python 3.10 untuk menggantikan penggunaan if-elif-else yang panjang dan rumit. Match case memungkinkan kita untuk mencocokkan nilai dengan pola tertentu dan menjalankan blok kode yang sesuai.

hari = input("Masukkan nama hari: ").lower()

match hari: 
    case "senin" | "selasa" | "rabu" | "kamis" | "jumat":
        print("Hari kerja")
    case "sabtu" | "minggu":
        print("Hari libur")
    case _:
        print("Nama hari tidak valid")