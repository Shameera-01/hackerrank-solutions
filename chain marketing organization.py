parent = input().strip()
choice = input().strip()
if choice == 'Y':
    children = input().split(',')
    children = [name.strip() for name in children]
    total=len(children)+1
    print("TOTAL MEMBERS:"+str(total))
    print("COMISSION DETAILS")
    print(parent + ":", len(children) * 500, "INR")
    for name in children:
        print(name + ":", 250, "INR")
else:
    print("Total Members: 1")
    print("Comission Details")
    print(parent + ": 250 INR")
