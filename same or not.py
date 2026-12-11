n=int(input())
a=[]
for i in range(n):
    a.append(int(input()))
even=0
odd=0
for i in a:
    if i%2==0:
        even+=1
    else:
        odd+=1
if even==n:
    print("Even")
elif odd==n:
    print("Odd")
else:
    print("Mixed")
