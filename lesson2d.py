#python dictionary-> its a key value pair

person={
    "firsrtname":"john",
    "lastname":"cason",
    "age":23,
    "favourite_colour":["blue","green"],
    "salary":50000



}
print(person)

print(person["firsrtname"])
print(person["salary"])

person["age"]=34
print(person)

#adding key and a value
person["passport"]="B00A145"
print(person)

#removing a key value
del person["lastname"]
print(person)