num1=int(input())
num2=int(input())
sum1=0
sum2=0
for i in range(1,num1+1):
    if num1%i==0:
        sum1+=i
for i in range(1,num2+1):
    if num2%i==0:
        sum2+=i
if sum1//num1==sum2//num2:
    print(f"The Given Number {num1} and {num2} are Friendly Pairs.")
else:
    print(f"The Given Number {num1} and {num2} are Not Friendly Pairs.")
