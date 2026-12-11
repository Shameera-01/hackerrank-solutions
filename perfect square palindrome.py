n=int(input())
i=1
while True:
    square=i*i
    if square>n:
        x=square
        pal=0
        while x>0:
            digit=x%10
            pal=pal*10+digit
            x=x//10
        if pal==square:
            print(square)
            break
    i+=1
