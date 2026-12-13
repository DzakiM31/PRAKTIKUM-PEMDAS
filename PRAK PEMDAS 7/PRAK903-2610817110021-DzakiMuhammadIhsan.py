n = int(input())
kota = []

for i in range(n):
    nama, lintang, bujur = input().split()
    data = (nama, float(lintang), float(bujur))    
    kota.append(data)

for k in kota:
    print(f"{k[0]} : lintang {k[1]}, bujur {k[2]}")

print("Tujuan pertama :", kota[0])