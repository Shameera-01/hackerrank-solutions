n=int(input())
a = list(map(int, input().split()))
minimum = a[0]
profit = 0
for i in range(1, n):
    if a[i] < minimum:
        minimum = a[i]
    elif a[i] - minimum > profit:
        profit = a[i] - minimum
print(profit)
