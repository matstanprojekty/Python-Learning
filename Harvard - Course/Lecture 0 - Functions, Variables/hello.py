# Ask user for their name
name = input("What is your name? ").strip().title()

# Split user's name into forst name and last name
first, last = name.split(" ")

# Remove whitespace from str and capitalize
#name = name.strip().title()

# Capitalize user's name
#name = name.capitalize()
#name = name.title()

# Say hello to user
print(f"Hello, {first}")
#print("Hello, " + name)
#print("Hello,", name) # automatically adds a space


 # in documentation we have all elements which are initially written into a function (here: one space between each argument, comma is a separator (only in this specific line of code), new line each time)
#print("Hello,", name, sep="@@@")

#print('hello, "friend" ')
#print("hello, \"friend\" ")

# parameters are the objects we are sending to the function
# method is a function built in a class