n = int(input())
arr = list(map(int, input().split()))
if n < 0:
    print("Invalid Input")
elif n != len(arr):
    print("Invalid Input")
elif n == 0:
    print("Invalid Input")
else:
    youngest = arr[0]
    oldest = arr[0]
    for i in arr:
        if i < 0:
            print("Invalid Input")
            break
        if i < youngest:
            youngest = i
        if i > oldest:
            oldest = i
    else:
        print("Youngest=" + str(youngest))
        print("Oldest=" + str(oldest))
