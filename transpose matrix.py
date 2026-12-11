n = int(input())
a = []
for i in range(n):
    b = []
    for j in range(n):
        b.append(int(input()))
    a.append(b)
print("Array elements are:")
for i in range(n):
    for j in range(n):
        print(a[i][j], end=" ")
    print()
print("Transpose matrix is:")
for i in range(n):
    for j in range(n):
        print(a[j][i], end=" ")
    print()
