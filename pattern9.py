n=int(input())
num=1
for i in range(n):
    for j in range(n):
        print("%02d" % num, end="\t")
        num += 1
    print()
