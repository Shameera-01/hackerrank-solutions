n = int(input())
a = list(map(int, input().split()))
k = int(input())
k = k % n
for i in range(k):
    temp = a[n-1]
    for j in range(n-1, 0, -1):
        a[j] = a[j-1]
    a[0] = temp
print(*a)
