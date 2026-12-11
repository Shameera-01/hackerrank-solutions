num=int(input())
if num<1 or num>9:
    print("Invalid Input")
else:
    square=num*num
    sum1=0
    while square>0:
        digit=square % 10
        sum1+=digit
        square//=10
    if sum1==num:
        print(f"{num:03d} is a Neon Number.")
    else:
        print(f"{num:04d} is not a Neon Number.")
