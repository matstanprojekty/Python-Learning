students = ["Harmione", "Harry", "Ron"]

# 1. Iterating Directly (for student in students:)
# Use this whenever you only care about the items themselves and don't need to know their position

# for student in students: # 
#     print(student)

# 2. Iterating by Index (for i in range(len(students)):)
# Use this when you need the index number—for example, to display a numbered list or to modify items inside the list at a specific position

for i in range(len(students)):
    print(i + 1, students[i])




# parenthasis are used to call functions or group things, while square brackets [] are used to create lists and access specific items inside them (indexing)