n=int(input())
arr=list(map(int,input().split()))
c=0
tot=0
print("The Perfect Square Values are",end=' ')
for i in range(n):
    for j in range(1,arr[i]+1):
        if j*j==arr[i]:
            print(arr[i],end=' ')
            c+=1
            tot+=arr[i]
            break
print()
print(f"The Number of Perfect Squares are {c}")
print(f"The Sum of Perfect Square is {tot}")
