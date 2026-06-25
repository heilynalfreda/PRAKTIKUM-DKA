import numpy as np

dtipe = np.dtype([
    ('NamaBarang', 'U50'),
    ('KodeBarang', 'U20'),
    ('Jumlah', 'i4'),
    ('HargaPerUnit', 'f8'),
    ('TotalInventaris', 'f8')
])

data = []

i = 1
while True:
    print("\nMasukkan data barang. Ketik 'selesai' untuk berhenti.")
    print(f"Data ke-{i}")
    NamaBarang = input("Nama Barang: ")
    
    if NamaBarang == "selesai":
        break

    KodeBarang = input("Kode Barang: ")
    Jumlah = int(input("Jumlah: "))
    HargaPerUnit = float(input("Harga Per Unit: "))
    TotalInventaris = Jumlah * HargaPerUnit
    data.append((NamaBarang, KodeBarang, Jumlah, HargaPerUnit, TotalInventaris))
    i += 1

barang = np.array(data, dtype=dtipe)
j=1
print("\n=== Data Barang ===")
for b in barang:
    print(f"Data ke-{j}")
    print(f"Nama Barang: {b['NamaBarang']} \nKode Barang: {b['KodeBarang']} \nJumlah: {b['Jumlah']} \nHarga Per Unit: {b['HargaPerUnit']} \nTotal Inventaris: {b['TotalInventaris']}\n")
    j+=1

print("=== Pencarian Barang ===")
key = input("Masukkan Kode Barang atau Nama Barang untuk mencari: ")

hasil = barang[(barang['NamaBarang'] == key) | (barang['KodeBarang'] == key)]
if len(hasil) > 0:
    for b in hasil:
        print(f"Nama Barang: {b['NamaBarang']} \nKode Barang: {b['KodeBarang']} \nJumlah: {b['Jumlah']} \nHarga Per Unit: {b['HargaPerUnit']} \nTotal Inventaris: {b['TotalInventaris']}\n")
else:
    print("Barang tidak ditemukan.\n")  