n = int(input())
a = list(map(int, input().split()))
k = int(input())
for i in range(0, n, k):
    j = i + k - 1
    if j >= n:
        j = n - 1
    while i < j:
        temp = a[i]
        a[i] = a[j]
        a[j] = temp
        i += 1
        j -= 1
print(*a)
