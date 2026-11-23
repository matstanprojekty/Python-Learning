def main():
    x = int(input("What's x: "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")

def is_even(number):
    return number % 2 == 0 # it already returns a boolean value (True or False) because of the comparison operator
#    if number % 2 == 0:
#        return True
#    else:
#        return False

main()