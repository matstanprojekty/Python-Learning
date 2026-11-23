score = int(input("Score: "))

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")

# the order means a lot in this particular example while python reads a code from the top to the bottom and checks conditions one after another

# Mutually exclusive means that two or more events or conditions cannot happen at the same time.