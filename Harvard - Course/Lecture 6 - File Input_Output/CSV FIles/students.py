names = {}

with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        names[name] = house
    
    for name in sorted(names):
        print(f"{name} is in {names[name]}")