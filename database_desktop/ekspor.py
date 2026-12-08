import csv

# Siapkan data yang akan diekspor (Header dan Baris Data)
headers = ["NIK", "Nama", "Jabatan"]
rows = [
    ["K001", "Budi Santoso", "Staf"],
    ["K002", "Siti Aminah", "Manager"],
    ["K003", "Ahmad Dani", "Developer"]
]

# Nama file tujuan ekspor
filename = "data_karyawan.csv"

# Proses penulisan file CSV
try:
    # Membuka file dalam mode tulis ('w')
    # newline='' digunakan agar tidak muncul baris kosong ganda di Windows
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        
        # Menuliskan baris header (kolom)
        writer.writerow(headers)
        
        # Menuliskan banyak baris data sekaligus
        writer.writerows(rows)
        
    print(f"Berhasil mengekspor data ke file '{filename}'!")

except Exception as e:
    print(f"Terjadi kesalahan saat ekspor: {e}")