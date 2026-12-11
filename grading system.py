str=input()
num1=int(input())
num2=int(input())
num3=int(input())
num4=int(input())
num5=int(input())
total_marks=num1+num2+num3+num4+num5
avg_marks=(num1+num2+num3+num4+num5)/5
print(f"Name of the Student:{str}")
print(f"Total Mark:{total_marks}")
print(f"Average Mark:{avg_marks}")
if(avg_marks==100):
    print("Grade Mark:S")
elif(avg_marks>=90 and avg_marks>=99):
    print("Grade Mark:A")
elif(avg_marks>=80 and avg_marks<=89):
    print("Grade Mark:B")
elif(avg_marks>=70 and avg_marks<=79):
    print("Grade Mark:C")
elif(avg_marks>=60 and avg_marks<=69):
    print("Grade Mark:D")
elif(avg_marks>=50 and avg_marks<=59):
    print("Grade Mark:E")
elif(avg_marks<=50):
    print("Grade Mark:Fail")      
