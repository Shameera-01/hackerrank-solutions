n=int(input())
a=n
sq=n*n
if n>1 and n<=9:
    while n>0 and n%10==sq%10:
        n=n//10
        sq=sq//10
    if n==0:
        print("The Number",float(a),"is Automorphic Number")
    else:
        print("The Number",float(a),"is Not Automorphic Number")
else:
    print("Invalid Input")
