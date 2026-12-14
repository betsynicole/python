income=int(input("Enter gross income"))
if income>=0 and income<=5999:
    print("Monthly contribution is 150")
elif income>=6000 and income<=7999:
    print("Monthly contribution is 300")
elif income>=8000 and income<=11999:
    print("Monthly contribution is 400")
elif income>=12000 and income<=14999:
    print("Monthly contribution is 500")
elif income>=15000 and income<=19999:
    print("Monthly contribution is 600")
elif income>=20000 and income<=24999:
    print("Monthly contribution is 750")
elif income>=25000 and income<=29999:
    print("Monthly contribution is 850")
elif income>=30000 and income<=49999:
    print("Monthly contribution is 1000")
elif income>=50000 and income<=99999:
    print("Monthly contribution is 1500")
elif income>=100000:
    print("Monthly contribution is 2000")
