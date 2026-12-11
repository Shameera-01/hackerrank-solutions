r = int(input())
c = int(input())
a = []
for i in range(r):
    row = list(map(int, input().split()))
    a.append(row)
max_count = 0
row_num = 0
for i in range(r):
    count = 0
    for j in range(c):
        if a[i][j] == 1:
            count += 1
    if count > max_count:
        max_count = count
        row_num = i + 1
print("Row", row_num, "has maximum number of 1's")
