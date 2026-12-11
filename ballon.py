n = int(input())
a = input().split()
for i in range(n):
    c = 0
    for j in range(n):
        if a[i] == a[j]:
            c += 1
    if c % 2 != 0:
        print(a[i])
        break
else:
    print("All are even")
