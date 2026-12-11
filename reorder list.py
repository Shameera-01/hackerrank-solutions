n = int(input())
a = list(map(int, input().split()))
b = []
i = 0
j = n - 1
while i <= j:
    b.append(a[i])
    if i != j:
        b.append(a[j])
    i += 1
    j -= 1
print("Reorder List is:")
print(b)
