s = input()
digit = 0
capital = 0
valid = 1
if len(s) < 4:
    valid = 0
if s[0] >= '0' and s[0] <= '9':
    valid = 0
for i in s:
    if i >= '0' and i <= '9':
        digit = 1
    if i >= 'A' and i <= 'Z':
        capital = 1
    if i == ' ' or i == '/':
        valid = 0
if digit == 0 or capital == 0:
    valid = 0
if valid == 1:
    print("Your Password is Valid")
else:
    print("Your Password is Invalid")
