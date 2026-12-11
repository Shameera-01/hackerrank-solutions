n = int(input().split(":")[1])
if n >= 3 and n <= 5:
    print("Season:Spring")
elif n >= 6 and n <= 8:
    print("Season:Summer")
elif n >= 9 and n <= 11:
    print("Season:Autumn")
elif n == 12 or n == 1 or n == 2:
    print("Season:Winter")
else:
    print("Invalid month")
