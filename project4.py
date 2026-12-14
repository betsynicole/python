print("---------------------")
print("Welcome to KFC")
print("---------------------")

while True:
    print("Our menu")
    print("------------------")
    print("1.Chicken bucket - ksh 1200")
    print("2.Chiken burger  - ksh 450")
    print("3.French fries   - ksh 250")
    print("4.Chicken wings  - ksh 600")
    print("5.Soda           - ksh 100")
    print("-----------------------")



    choice=input("Enter your food choice(1-5):")

    quantity=int(input("Enter quantity:"))

    if choice=="1":
        food="Chiken bucket"
        price=1200
    elif choice=="2":
        food="Chicken burger"
        price=450
    elif choice=="3":
        food="French fries"
        price=250
    elif choice=="4":
        food="Chicken wings"
        price=600
    elif choice=="5":
        food="Soda"
        price=100

    else:
        food="Invalid selection"
        price=0


    total=price*quantity

    print("-----------------------")
    print("Order summary")
    print("Food",food)
    print("Quantity",quantity)
    print("Total:ksh",total)