s = input()
ch1 = input()
ch2 = input()
result = ""
for ch in s:
    if ch == ch1:
        result += ch2
    elif ch == ch2:
        result += ch1
    else:
        result += ch
print(result)
