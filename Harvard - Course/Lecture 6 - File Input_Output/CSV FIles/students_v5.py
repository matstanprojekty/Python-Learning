import csv

name = input("What's your name? ")
home = input("What's your home? ")

with open("students_v3.csv", "a", newline="") as file: 
    # on Windows we need to implement newline because due to standard \r\n it adds extra \r and it looks \r\r\n
    writer = csv.DictWriter(file, fieldnames=["name", "home"]) # it gives the names of the columns in the csv file
    writer.writerow({"name": name, "home": home})
