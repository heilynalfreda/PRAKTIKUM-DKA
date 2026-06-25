import numpy as np   
import random

list_nama = []
list_kode = []

n= int(input("Masukkan jumlah pelanggan: "))
data = np.zeros((n,2))

for i in range(n):
    print(f"\nData Pelanggan {i+1}")
    nama = input("Nama: ")
    TotalBelanja = float(input("Total Belanja: "))
    JumlahTransaksi = int(input("Jumlah Transaksi: "))
    kode = f"UND-{random.randint(1000,9999)}"
    list_nama.append(nama)
    list_kode.append(kode)
    data[i] = [TotalBelanja, JumlahTransaksi]

mean= np.mean(data[:,0])
print(f"Rata-rata Total Belanja: {mean:.2f}")

undian = []
bobot_slot=[]

print("====== Daftar Seluruh Pelanggan ======")
for i in range(n):
    TotalBelanja = data[i, 0]
    JumlahTransaksi = data[i, 1]
    is_prioritas = TotalBelanja > mean
    
    if JumlahTransaksi >= 3:
        if TotalBelanja < 300000: slot = 1
        elif TotalBelanja <= 700000: slot = 2
        else: slot = 3
        if is_prioritas: slot += 2      

    if JumlahTransaksi >=3:
        status = "Berhak Undian"
    else:
        status = "Tidak Berhak Undian"

    undian.append(list_nama[i])
    bobot_slot.append(slot)

    print(f"Nama: {list_nama[i]} | Kode: {list_kode[i]} | Total Belanja: {TotalBelanja:.2f} | Jumlah Transaksi: {JumlahTransaksi} | Slot: {slot} | Status: {status}")

print("\n--- Hasil Undian  ---")

if len(undian) >= 2:
    # pemenang pertama
    pemenang1 = random.choices(undian, weights=bobot_slot, k=1)[0] 
    
    # hapus pemenang 1 biar ga menang dua kali
    idx_p1 = undian.index(pemenang1)
    undian.pop(idx_p1)
    bobot_slot.pop(idx_p1)
    
    pemenang2 = random.choices(undian, weights=bobot_slot, k=1)[0]
    
    print(f"Pemenang 1: {pemenang1}")
    print(f"Pemenang 2: {pemenang2}")
else:
    print("Peserta tidak cukup untuk diundi.")
        
cari_kode = input("\nMasukkan kode undian untuk cari data: ")
if cari_kode in list_kode:
    idx = list_kode.index(cari_kode) #index untuk mencari index dari kode yang dimasukkan
    print(f"Nama: {list_nama[idx]}, Total Belanja: {data[idx,0]}") #print nama dan total belanja berdasarkan index yang ditemukan
else:
    print("Kode tidak ditemukan.")