while True:
    print("Pilih program")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Exit")
    pilihan = int(input("Masukkan Pilihan : "))

    if pilihan == 5:
        print("Terimakasih, telah menggunakan kalkulator DZAKI")
        break                                  
    elif pilihan >= 1 and pilihan <= 4:
        a = float(input("Masukkan nilai pertama : "))
        b = float(input("Masukkan nilai kedua : "))

        if pilihan == 1:
            print("Hasil penjumlahan antara %.2f dengan %.2f adalah %.2f" % (a, b, a + b))
        elif pilihan == 2:
            print("Hasil pengurangan antara %.2f dengan %.2f adalah %.2f" % (a, b, a - b))
        elif pilihan == 3:
            print("Hasil perkalian antara %.2f dengan %.2f adalah %.2f" % (a, b, a * b))
        else:
            print("Hasil pembagian antara %.2f dengan %.2f adalah %.2f" % (a, b, a / b))
    else:
        print("Input anda salah, silahkan coba lagi")