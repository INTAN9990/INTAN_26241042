nama = input("Masukkan Nama Lengkap: ")
nim = input ("Masukan NIM: ")
nilai = float(input("Masukan nilai akhir: "))
kehadiran = float(input("masukan kehadiran (%):"))
#TUGAS 1:if-elif-else -> simpan nilai huruf A/B/C/D
if 85 <= nilai <=100:
    huruf = "A"
elif 70 <= nilai < 85:
    huruf = "B"
elif 55 <= nilai < 70:
    huruf = "C"
else:
    huruf = "D"

#TUGAS 2: satu if-else dengan operator end
if  nilai >= 70 and kehadiran >= 80:
    status = "Lulus"
else:
    status = "Tidak Lulus"
#TUGAS 3:Tampilkan laporan haril dengan print()
print("====== HASIL AKADEMIK ======")
print("Nama     :",nama)
print("NIM      :",nim)
print("Nilai Akhir  :",nilai)
print("Kehadiran  :",kehadiran, "%")
print("Nilai Huruf   :",huruf)
print("status   :",status)
print("==========================================")