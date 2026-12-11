quantity,raw,labour,packaging=map(int,input().split())
cost = raw + labour + packaging
total = quantity * cost
print("Cost Per Product:", cost)
print("Total Manufacturing Cost:", total)
