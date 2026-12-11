n=int(input())
for i in range(1,n+1):
    for j in range(1,n+1):
        if(j<=n-i):
            print(" ",end="")
        else:
            print("*",end="")
    print()
for i in range(1,n+1):
    for j in range(1,n+1):
        if(j<=i-0):
            print(" ",end="")
        else:
            print("*",end="")
    print()
