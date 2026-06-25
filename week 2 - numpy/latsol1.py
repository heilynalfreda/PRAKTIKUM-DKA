import numpy as np

dtipe = np.dtype([
    ('Nama', 'U50'), 
    ('NIM', 'U20'), 
    ('Nilai', 'f4'), 
    ('TahunMasuk', 'i4')
])

data = []

i = 1

while True:
    print("\nMasukkan data mahasiswa. Ketik 'selesai' untuk berhenti.")
    print(f"Data ke-{i}")
    Nama = input("Nama: ")
    
    if Nama == "selesai":
        break

    NIM = input("NIM: ")
    Nilai = float(input("Nilai: "))
    TahunMasuk = int(input("Tahun Masuk: "))

    data.append((Nama, NIM, Nilai, TahunMasuk))
    i += 1

mahasiswa = np.array(data, dtype=dtipe)

j=1
print("\n=== Data Mahasiswa ===")
for mhs in mahasiswa:
    print(f"Data ke-{j}")
    print(f"Nama: {mhs['Nama']} \nNIM: {mhs['NIM']} \nNilai: {mhs['Nilai']} \nTahun Masuk: {mhs['TahunMasuk']}")
    print()
    j+=1

Nilai = mahasiswa['Nilai']

print("=== Statistik Nilai ===")
print(f"Nilai Tertinggi: {np.max(Nilai)}")
print(f"Nilai Terendah: {np.min(Nilai)}")
print(f"Rata-rata: {np.mean(Nilai):.2f}")

print("\n=== Pencarian Mahasiswa ===")
key = input("Masukkan Nama atau NIM untuk mencari: ")

hasil = mahasiswa[(mahasiswa['Nama'] == key) | (mahasiswa['NIM'] == key)]

if len(hasil) > 0:
    for mhs in hasil:
        print(f"Nama: {mhs['Nama']} \nNIM: {mhs['NIM']} \nNilai: {mhs['Nilai']} \nTahun Masuk: {mhs['TahunMasuk']}\n")
else:
    print("Mahasiswa tidak ditemukan.\n")