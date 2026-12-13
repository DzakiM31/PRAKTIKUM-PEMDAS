r = float(input("Masukkan jari-jari: "))
t = float(input("Masukkan tinggi: "))

volume = 22/7 * r * r * t
luas = 2 * 22/7 * r * (r + t)
keliling = 2 * 22/7 * r

print(f"Volume = {volume:.2f}")
print(f"Luas = {luas:.2f}")
print(f"Keliling = {keliling:.2f}")