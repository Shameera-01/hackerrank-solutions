name,arrear,cgpa=str(input()),int(input()),int(input())
arrear=int(arrear)
cgpa=int(cgpa)
print("Name of the Student:"+name)
if(arrear==1 and cgpa>70) or (arrear<=2 and cgpa>75):
    print(name, "is Eligible for Placement")
else:
    print(name, "is Not Eligible for Placement")
