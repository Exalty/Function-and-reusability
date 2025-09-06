import os
from convert import cek, convert, terus

lanjut = False

while lanjut is False:
    value = float(input("Masukkan nilai suhu: "))
    dari = input("Dari satuan (C/K/F): ")
    ke = input("Ke satuan (C/K/F): ")
    
    tes = cek(dari, ke)
    
    if tes is False:
        print("Masukan satuan suhu yang benar!")
        print("Silahkan coba lagi")
        lanjut = terus()
    else:
        hasil = convert(value, dari, ke)
        print(f"Hasil konversi: ", hasil)
        lanjut = terus()
    os.system('cls')
        