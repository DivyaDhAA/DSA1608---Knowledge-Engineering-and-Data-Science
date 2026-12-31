knowledge = {}

n = int(input("Enter number of facts: "))

for i in range(n):
    name = input("Enter object: ")
    category = input("Enter category: ")
    knowledge[name] = category

print("Acquired Knowledge:")

for name in knowledge:
    print(name, ":", knowledge[name])
