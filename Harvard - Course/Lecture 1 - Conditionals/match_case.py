name = input("What's your name?: ")

match name:
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindoor")
    case "Draco":
        print("Slytherin")
    case _: # else
        print("Who?")




# if name == ("Harry" or "Hermione" or "Ron"):
#     print("Gryffindoor")
# elif name == "Draco":
#     print("Slytherin")
# else:
#     print("Who?")


