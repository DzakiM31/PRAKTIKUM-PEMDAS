n = int(input())
stok = {}

for i in range(n):
    nama, jumlah = input().split()
    stok[nama] = int(jumlah)

m = int(input())

for i in range(m):
    nama, jual = input().split()
    jual = int(jual)

    if nama not in stok:
        print(f"Barang {nama} tidak ada")
    elif stok[nama] < jual:
        print(f"Stok {nama} tidak cukup")
    else:
        stok[nama] = stok[nama] - jual
        print(f"Terjual {nama} {jual}, sisa {stok[nama]}")

print("Stok akhir :", stok)