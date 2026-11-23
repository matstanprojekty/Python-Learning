# we can assign a value to variable in function to give it when there is no argument sent

def main():
    name = input("What's your name? ")
    hello(name)

def hello(to="world"):
    print("Hello,", to)

main()

# created value exists only in the specific scope
