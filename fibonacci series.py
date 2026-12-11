n=int(input())
m=int(input())
if n<1 or n>20 or m<1 or m>20:
    print("Invalid Input")
else:
    a=0
    b=1
    total=0
    for i in range(1,m+1):
        if i>=n:
            total+=a
        a,b=b,a+b
    print(f"The Sum of Fibonacci value is {float(total)}")
