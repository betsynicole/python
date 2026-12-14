#python list-> its an ordered collection of items

cars=["Honda","Nissan","Surf","Mazda","Volkswagon"]

print(cars)

print(cars[2])

print(cars[4])

#slicing

print(cars[0:3])

print(cars[2:5])

print(cars[:4])
print(cars[1:])
#list are mutable, can be apdated
cars.append("BMW")

print(cars)

cars.append("G wagon")

print(cars)

#inserting at a specific position
cars.insert(2,"toyota")
print(cars)

#Removing items
cars.remove("Mazda")
print(cars)

#Reversing
cars.reverse()
print(cars)