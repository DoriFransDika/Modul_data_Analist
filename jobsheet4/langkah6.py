nilai = 80 # mengisi variabel nilai dengan angka 80
if nilai >= 75: # kondisi paling ketat dicek lebih dulu: apakah nilai >= 75 (perbaikan dari urutan bug)
    print("Lulus") # mencetak "Lulus" jika nilai minimal 75
elif nilai > 60: # jika tidak >= 75, cek apakah nilai > 60
    print("Cukup") # mencetak "Cukup" jika nilai di atas 60 dan di bawah 75
