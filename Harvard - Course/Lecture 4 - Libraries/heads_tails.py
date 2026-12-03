import random

counter_heads = 0
counter_tails = 0

while True:
    value = int(input("What do you want to do: 1) play 2) leave \n"))

    if value == 1:
        coin = random.choice(["heads", "tails"])
        if coin == "heads":
                counter_heads += 1
        else:
             counter_tails += 1
        print(coin)

    else:
        print(f"Total score: \nHEADS:{counter_heads} \nTAILS:{counter_tails}\n")

        sum = counter_tails + counter_heads
        counter_heads_p = (counter_heads/sum)
        counter_tails_p = (counter_tails/sum)

        print(f"Total score in percentages: \nHEADS: {counter_heads_p:.0%} \nTAILS: {counter_tails_p:.0%}")
        break