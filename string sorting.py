s=input()
a=list(s)
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if a[i] > a[j]:
            a[i], a[j] = a[j], a[i]
print("The sorted string is", end=" ")
for i in a:
    print(i, end="")
