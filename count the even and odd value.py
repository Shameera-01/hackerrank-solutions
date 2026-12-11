num1=int(input())
num2=int(input())
even_sum=0
odd_sum=0
if (num1>1 and num2>1 and num1<100 and num2<100):
   for i in range(num1,num2+1):
     if i%2==0:
        even_sum+=i
     else:
        odd_sum+=i
   print(f"The Even Sum value is {float(even_sum):.2f}")
   print(f"The Odd Sum value is {float(odd_sum):.2f}")
else:
    print("Invalid Input")
