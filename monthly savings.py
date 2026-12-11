salary,rent,food,transport=map(int,input().split())
total=rent+food+transport
monthly=salary-total
annual=monthly*12
print("Total Expenses:", total)
print("Monthly Savings:", monthly)
print("Annual Savings:", annual)
