n=int(input())
a=list(map(int,input().split()))
for i in range(n):
    x=-1
    for j in range(i+1,n):
        if a[j]<a[i]:
            x=a[j]
            break
    print(x,end=" ")
