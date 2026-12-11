n=int(input())
for i in range(1, n + 1):
    print(" " * (n - i), end="")
    if i == 1:
        print("1")
    else:
        print("1", end="")
        ch = 65
        for k in range(2 * i - 3):
            print(chr(ch), end="")
            ch = ch + 1
        print("1")
