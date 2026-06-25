import numpy as np

nama_mhs =[]
nilai_mhs= np.empty((0, 3))
bobot = np.array([0.3, 0.3, 0.4])

while True:
    print("\n===== Menu Mahasiswa =====")
    print(" 1. Input Data Mahasiswa"
          "\n 2. Tampilkan Array Nilai"
          "\n 3. Nilai AKhir Mahasiswa"
          "\n 4. Analisis Nilai Kelas"
          "\n 5. Tampilkan 3 Nilai Tertinggi"
          " \n 6. Cari Data Mahasiswa"
          "\n 7. Update Nilai Mahasiswa"
          "\n 8. Hapus Mahasiswa"
          "\n 9. Keluar" )
    pilihan = input("Masukkan pilihan: ")

    if pilihan == '1':
        n= int(input("Masukkan jumlah mahasiswa: "))
        for _ in range(n):
            print()
            nama_mhs.append(input("Nama: "))
            tugas = float(input("Tugas: "))
            uts = float(input("UTS: "))
            uas = float(input("UAS: "))
            nilai_mhs = np.append(nilai_mhs, [[tugas, uts, uas]], axis=0)

    elif pilihan == '2':
        print("\nArray Nilai Mahasiswa:")
        print(nilai_mhs)

    elif pilihan == '3':
        nilai_akhir = np.dot(nilai_mhs, bobot) #dot untuk mengalikan nilai_mhs dengan bobot untuk mendapatkan nilai akhir
        print("\nNilai Akhir Mahasiswa:")
        for i in range(len(nama_mhs)):
            print(f"{nama_mhs[i]}: {nilai_akhir[i]:.2f}")

    elif pilihan == '4':
        nilai_akhir = np.dot(nilai_mhs, bobot)
        print("\nAnalisis Nilai Kelas:")
        print(f"Rata-rata: {np.mean(nilai_akhir):.2f}")
        print(f"Median: {np.median(nilai_akhir):.2f}")
        print("Nilai UAS Mahasiswa > Median: ")
        for i in range(len(nama_mhs)):
            if nilai_mhs[i,2] > np.median(nilai_akhir):
                print(f"{nama_mhs[i]}: {nilai_mhs[i][2]:.2f}")

    elif pilihan == '5':
        nilai_akhir = np.dot(nilai_mhs, bobot) 
        top_indices = np.argsort(nilai_akhir)[-3:] #argsort untuk mengurutkan nilai akhir dan mengambil index dari 3 nilai tertinggi dengan slicing [-3:]
        print("\n3 Nilai Tertinggi:")
        for i in top_indices:
            print(f"{nama_mhs[i]}: {nilai_akhir[i]:.2f}")

    elif pilihan == '6':
        cari = input("\nMasukkan nama mahasiswa yang ingin dicari: ")
        if cari in nama_mhs:
            index = nama_mhs.index(cari) #index untuk mencari index dari nama mahasiswa yang dimasukkan
            print(f"Data Mahasiswa: {nama_mhs[index]} \nTugas: {nilai_mhs[index][0]} \nUTS: {nilai_mhs[index][1]} \nUAS: {nilai_mhs[index][2]}")
        else:
            print("Mahasiswa tidak ditemukan.")

    elif pilihan == '7':
        update = input("\nMasukkan nama mahasiswa yang ingin diupdate nilainya: ")
        if update in nama_mhs:
            index = nama_mhs.index(update)
            tugas = float(input("Tugas: "))
            uts = float(input("UTS: "))
            uas = float(input("UAS: "))
            nilai_mhs[index] = [tugas, uts, uas]
            print("Nilai berhasil diupdate.")
        else:
            print("Mahasiswa tidak ditemukan.") 
    
    elif pilihan == '8':
        hapus = input("\nMasukkan nama mahasiswa yang ingin dihapus: ")
        if hapus in nama_mhs:
            index = nama_mhs.index(hapus)
            nama_mhs.pop(index)
            nilai_mhs = np.delete(nilai_mhs, index, axis=0)
            print("Mahasiswa berhasil dihapus.")
        else:
            print("Mahasiswa tidak ditemukan.")

    elif pilihan == '9':
        print("\nProgram selesai.")
        break