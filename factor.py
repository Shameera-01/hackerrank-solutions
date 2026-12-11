n=int(input())
if n==0:
    print("No Factors")
else:
    n=abs(n)
    for i in range(1,n+1):
        if n%i==0:
            print(i, end=" ")
