num=int(input())
if num>=1 and num<=100:
    if(num%2==0):
         print(f"The Given Number {num:03d} is Even.")
    else:
         print(f"The Given Number {num:03d} is Odd.")
else:
    print("Invalid Input")
