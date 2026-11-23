def main():
    # sender = "Princess"
    names = ["Mario", "Lugi", "Daisy", "Yoshi"]
    for name in names:
        print(write_letter(name, "Princess Peach"))


    # for name in names:
    #     print(write_letter(name, sender))

    # for _ in range(int(input("What's the number of guest?"))):
    #     print(write_letter(input("Who is the receiver:? "), "Princess Peach"))

def write_letter(receiver, sender):
    return f"""
    +~~~~~~~~~~~~~~~~~~~~~~~~~~+
    Dear {receiver},

    You are cordially invited to a ball at 
    Peach's Castle this evening, 7:00 PM.

    Sincerely,
    {sender}
    +~~~~~~~~~~~~~~~~~~~~~~~~~~+
"""

main()