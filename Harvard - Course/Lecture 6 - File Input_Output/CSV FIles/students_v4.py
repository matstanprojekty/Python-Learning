import csv

students = []

with open("students_v2.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        students.append({"name": row["name"], "home": row["home"]})

for student in sorted(students, key=lambda student: student["name"]):
    # it means that here comes a function but it doesn't have a name, it's anonymous
    print(f"{student['name']} is in {student['home']}")

