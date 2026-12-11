num=float(input())
if num<0:
    print("Invalid Input")
else:
    sum1=0
    for i in range(1,int(num)):
        if num%i==0:
            sum1+=i
    if num>0 and sum1==num:
        print(f"The Number {num} is a Perfect Number.")
    else:
        print(f"The Number {num} is a Not Perfect Number.")
