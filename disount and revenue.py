price=float(input())
quantity=int(input())
revenue=price*quantity
if revenue>5000:
    discount=(revenue*10)/100
else:
    discount=0
net_revenue=revenue-discount
if discount==0:
    print("The discount is Rs.0")
else:
    print(f"The discount is Rs.{discount:.2f}")
print(f"The net revenue is Rs.{net_revenue:.2f}")
