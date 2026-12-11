N=int(input())
if N>9 and N<100:
    digit1=N//10
    digit2=N%10
    total=digit1+digit2
    print(f"Sum of Digit {N} is {total:03d}")
else:
    print("Invalid Input")

