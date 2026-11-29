def main():
    x = get_int()
    print(f"x is {x}")

def get_int():
    while True:
        try:
            return int(input("What's x? "))
        except ValueError:
            print("x is not an integer")
        # else:
        #     return x # return has is tw-in-one function that gives back a value but also puts and end to out function

main()