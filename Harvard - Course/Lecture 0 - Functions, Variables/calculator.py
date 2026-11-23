x = float(input("What's x?: ")) # first the nested function is taken and then sent to the "int" function
y = float(input("What's y?: "))

#z = round(x / y, 2)
z = x/y

print(f"{z:.2f}")

#z = int(x) + int(y) 
#print(f"{z:,}".replace(",",".")) 
# we read it from the left (first nested elements) to the right and then we go to the "print" function which is superior to our inferior execution
# built-in is only the "comma", to use other decimanl point divider we have to use the replace function

# square brackers most of the time means that something is optional