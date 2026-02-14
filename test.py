print("hello python")

name = "monique"
age = 25
is_student = True
print(name)
print(type(age))

name = input("entrez votre nom")
print(f"bonjour {name}")

age = 18

if age >= 18:
    print("vous etes majeur")
else: 
    print("vous etes mineur")

for i in range(6):
    print(i)

fruits = ["pomme", "banane", "orange"]

for fruit in fruits:
    print(fruit)

fruits.append("prunne")
print(fruits)

fruits.insert(2,"ananas")
print(fruits)
print(len(fruits))
fruits.sort()
print(fruits)

man = {
    "Student" : True,
    "height"  : 1.30
}

user = {
    "name": "Monique",
    "sexe": "M",
    "age" : "20"
}

user.update(man)


