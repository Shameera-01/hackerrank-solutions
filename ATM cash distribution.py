amount=int(input())
n500 = amount // 500
amount = amount % 500
n200 = amount // 200
amount = amount % 200
n50 = amount // 50
print("500 Notes:", n500)
print("200 Notes:", n200)
print("50 Notes:", n50)
