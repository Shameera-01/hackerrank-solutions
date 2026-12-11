n = int(input())
m = int(input())
a = list(map(int, input().split()))
total = 0
for i in a:
    total += i
bus = total // m
if total % m != 0:
    bus += 1
print(bus)
