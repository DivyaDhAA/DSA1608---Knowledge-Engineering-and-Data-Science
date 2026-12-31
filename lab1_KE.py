knowledge = {
    "Dog": "Animal",
    "Rose": "Flower",
    "Apple": "Fruit",
    "Car": "Vehicle"
}

name = input("Enter an object: ")

if name in knowledge:
    print(name, "is a", knowledge[name])
else:
    print("Knowledge not found")
