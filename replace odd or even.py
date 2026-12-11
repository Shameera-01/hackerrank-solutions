n = int(input())
arr = list(map(int, input().split()))
print("Before Replacement of value 0 and 1:", end="")
for i in arr:
    print(i, end=" ")
print("\nAfter Replacement of value 0 and 1:", end="")
for i in range(n):
    if arr[i] % 2 == 0:
        arr[i] = 0
    else:
        arr[i] = 1
for i in arr:
    print(i, end=" ")
