basic,hra,da,tax=map(int, input().split())
gross=basic+hra+da
net=gross-tax
print("Gross Salary:", gross)
print("Net Salary:", net)
