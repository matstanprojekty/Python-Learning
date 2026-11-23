students = [
    {"name" : "Harmony", "house" : "Gryffindor", "patronus" : "Otter"},
    {"name" : "Harry", "house" : "Gryffindor", "patronus" : "Stag"},
    {"name" : "Ron", "house" : "Gryffindor", "patronus" : "Jack Russell"},
    {"name" : "Draco", "house" : "Slytherin", "patronus" : None},
]
print(len(students))

for number in range(len(students)):
    print(number, students[number]["name"], students[number]["house"], sep=", ")

# square brackets [] are the universal lookup operator - you use them whenever you want to reach inside any container (whether it's a list, a dictionary, a tuple, or even a string) to grab a specific item