s = input()
star = s.count('*')
hash = s.count('#')
diff = abs(star - hash)
if diff == 0:
    result = "0"
elif diff % 2 == 0:
    result = "0" + str(diff)
else:
    result = "00" + str(diff)
print("The Difference of the character in the given string:", result)
