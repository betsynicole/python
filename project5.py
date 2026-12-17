print("-------------------")
print("Welcome to mwangaza shop")
print("--------------------")
def total(price,Quantity):
    total=price*Quantity
    print("total is",total)



menu={
    1: {"item":"soap","price":200},
    2: {"item":"pen","price":50},
    3: {"item":"rubber","price":5},
    4: {"item":"bread","price":65},
    5: {"item":"Milk","price":80},
    6: {"item":"Yoghurt","price":50},
    7: {"item":"Flour","price":260},
    8: {"item":"Book","price":50},
    9: {"item":"Salt","price":190},
    10: {"item":"Sugar","price":200},
    11:{"item":"Cake","price":1000},
    12:{"item":"Cooking oil","price":100},
    13: {"item":"Soda","price":80},
    14: {"item":"Ice cream","price":70},
    15: {"item":"Blue band","price":50}
}

while True:
    print("Menu")
    print("------------------")
    for number,item in menu.items():
        print(number,item["item"],"-ksh", item["price"])
    print("0. Exit")


    
    choice=int(input("Enter your item choice:"))
    if choice==0:
        break
    if choice not in menu:
        print("Invalid choice")
        continue
    Quantity=int(input("Enter quantity:"))

    Item=menu[choice]["item"]
    price=menu[choice]["price"]


    


    
    print("--------------")
    print("Order summary")
    print("Item",item)
    total(price,Quantity)










