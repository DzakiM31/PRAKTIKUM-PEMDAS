n = int(input())

input()                                  
A = []
for i in range(n):
    A.append(list(map(int, input().split())))

input()                                  
B = []
for i in range(n):
    B.append(list(map(int, input().split())))

print("Matriks AXB")
for i in range(n):
    for j in range(n):
        total = 0
        for k in range(n):
            total = total + A[i][k] * B[k][j]
        if j < n - 1:
            print(total, end=" ")
        else:
            print(total)