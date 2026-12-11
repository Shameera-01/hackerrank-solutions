ch=input()
if ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz":
    if ch in "AEIOUaeiou":
        print(f"The Character {ch} is Vowel")
    else:
        print(f"The Character {ch} is Consonant")
else:
    print("Invalid Input")
