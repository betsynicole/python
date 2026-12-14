print("---------------------")
print("Welcome to abc bank")
print("--------------------")
name=input("Enter your full name")
phone=int(input("Enter phone number:"))
balance=0


while True:
    print("-----------Bank menu---------")
    print("1.Deposit money")
    print("2.Withdraw money")
    print("3.check balance")
    print("4.Exit")



    choice=input("choose an option\n")

    if choice=="1":
        amount=float(input("Enter the amount to deposit:ksh"))
        if amount>0:
            balance=balance+amount
            print("Deposit successful")
        else:
            print("Enter invalid amount")
    elif choice=="2":
        amount=float(input("Enter amount to withdraw: ksh"))
        if amount<=0:
            print("Enter a valid amount")
        elif amount<=balance:
            balance=balance-amount
            print("Withdraw successful")
        else:
            print("Insufficient balance")
    elif choice=="3":
        print("Account name:",name)
        print("Account phone number:",phone)
        print("Your balance:ksh",balance)
    elif choice=="4":
        print("Thank u for banking with us")
        break
    else:
        print("Invalid choice, Please try again")

