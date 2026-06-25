nama = input("Masukkan nama mahasiswa: ") #input nama mahasiswa dan simpan di variabel nama
tugas = int(input("Masukkan nilai tugas   : ")) #input nilai tugas dan simpan di variabel tugas
uts = int(input("Masukkan nilai UTS     : ")) #input nilai UTS dan simpan di variabel uts
uas = int(input("Masukkan nilai UAS     : ")) #input nilai UAS dan simpan di variabel uas

nilaitugas = tugas * 0.2 #bobot nilai tugas adalah 20%, maka nilaitugas = nilai tugas * 0.2
nilaiuts = uts * 0.35 #bobot nilai UTS adalah 35%, maka nilaiuts = nilai UTS * 0.35
nilaiuas = uas * 0.45 #bobot nilai UAS adalah 45%, maka nilaiuas = nilai UAS * 0.45 
nilaiakhir = nilaitugas + nilaiuts + nilaiuas #nilai akhir = total nilai tugas, uts, uas

print("------------------------------")
print("Nama Mahasiswa:", nama) #output nama mahasiswa
print("Nilai Tugas   :", float(tugas)) #output nilai tugas dengan tipe data float
print("Nilai UTS     :", float(uts)) #output nilai UTS dengan tipe data float
print("Nilai UAS     :", float(uas)) #output nilai UAS dengan tipe data float
print("------------------------------")
print("Nilai Akhir   : {:.2f}".format(nilaiakhir)) #output nilai akhir dengan 2 angka di belakang koma
