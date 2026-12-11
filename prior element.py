n = int(input())
arr = list(map(int, input().split()))
count = 1
largest = arr[0]
for i in range(1, n):
    if arr[i] > largest:
        count += 1
        largest = arr[i]
print(count)
