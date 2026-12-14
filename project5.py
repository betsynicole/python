print("-------------------")
print("Welcome to mwangaza shop")
print("--------------------")

while True:
    print("Menu")
    print("------------------")
    print("1.Milk      - ksh 80")
    print("2.Bread     - ksh 65")
    print("3.Blue band - ksh 50")
    print("4.Soda      - ksh 100")
    print("5.ice pop   - ksh 50")
    print("----------------")

     
    choice=input("Enter your item choice(1-5):")

    Quantity=int(input("Enter quantity"))

    if choice=="1":
        item="Milk"
        price=80
    if choice=="2":
        item="bread"
        price=65
    if choice=="3":
        item="Blue band"
        price=50
    if choice=="4":
        item="Soda"
        price=100
    if choice=="5":
        item="ice pop"
        price=50


    total=price*Quantity
    print("--------------")
    print("Order summary")
    print("Item",item)
    print("Quantity",Quantity)
    print("Total: ksh",total)





