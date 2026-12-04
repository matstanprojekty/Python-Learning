import sys

if len(sys.argv) < 2:
    sys.exit("Too few arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many arguments") # sys.exit is used when we want to terminate our program earlier (break - loops ; return - functions)
print("hello, my name is", sys.argv[1])
