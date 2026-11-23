results = ["Mario", "Luigi"]
results.append("Princess Peach")
results.append("Yoshi")
results.append("Koopa Tropaa")
results.append("Toad")

results.append(["Bowser", "Donkey Kong Jr"]) # can not be used to add a second list to previous one
results.remove(["Bowser", "Donkey Kong Jr"])
results.extend(["Bowser", "Donkey Kong Jr"])

print(results)