n=int(input())
nums=list(map(int, input().split()))
k=int(input())
count=0
for i in range(n):
    s=0
    for j in range(i, n):
        s+=nums[j]
        if s==k:
            count+=1
print(count)
