import random

cards = ["jack" , "queen", "king"]

def main():
    print(random.choices(cards, k=2)) # it works like this: it takes a card from the given deck, checks it, writes it down and then returns it to the previous deck so it is still possible to be drawed

    print(random.sample(cards, k=2)) # no possibility to draw the same value

    random.seed(0)
    print(random.choices(cards, weights=[75,20,5], k=2)) # weights

main()