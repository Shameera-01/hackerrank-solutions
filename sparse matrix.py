n = int(input())
a = []
count = 0
for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)
    for j in row:
        if j == 0:
            count += 1
total = n * len(a[0])
if count > total / 2:
    print("Matrix is a Sparse Matrix")
else:
    print("Matrix is not a Sparse Matrix")
