results = ["Mario", "Luigi", "Bowser", "Princess", "Yoshi", "Koopa Troopa", "Toad", "Bowser", "Kroko"]

results.remove("Bowser") # only the first appearance of this element in the list (if we have two instances of it the first one is only removed)
results.insert(1, "Bowler") # insert gives the possibility to decide on which index we want to insert our value in comparison to append method which assign value to the last possible index in a list
results.reverse()

print(results)
