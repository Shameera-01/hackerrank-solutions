r = int(input())
unit = int(input())
n = int(input())
arr = list(map(int, input().split()))
total = r * unit
food = 0
count = 0
for i in arr:
    food += i
    count += 1
    if food >= total:
        break
if food < total:
    print(0)
else:
    print("Amount of food in 1st", count, "houses is sufficient for all the rats")
