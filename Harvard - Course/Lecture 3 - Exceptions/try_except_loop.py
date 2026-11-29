while True:
    try:
        x = int(input("What's x? "))
    except ValueError:
        print("x is not an integer")
    else: # else is associated with a try block, not with a except block
        break

print(f"x is {x}")