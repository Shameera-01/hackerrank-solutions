t = int(input())
e = list(map(int, input().split()))
l = list(map(int, input().split()))
guests = 0
maximum = 0
for i in range(t):
    guests = guests + e[i] - l[i]
    if guests > maximum:
        maximum = guests
print("Maximum number of guests within", t, "hours is", maximum)
