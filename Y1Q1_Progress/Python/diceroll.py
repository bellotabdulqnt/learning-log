import random
import csv
from statistics import mean, stdev
import matplotlib.pyplot as plt

class Dice:
    def __init__(self, rolls, sides=6, die=1):
        self.rolls = rolls
        self.sides = sides
        self.die = die

    def __str__(self):
        if self.die == 1:
            return f"A single {self.sides}-sided dice rolled {self.rolls} times"
        else:
            return f"{self.die} {self.sides}-sided die rolled {self.rolls} times"

    def game(self):
        with open("rolls.csv", "w", newline='') as dicelog:
            dicefaces = [i+1 for i in range(self.sides)]
            dicewriter = csv.DictWriter(dicelog, fieldnames=["count", "value"])
            dicewriter.writeheader()

            for j in range(self.rolls):
                dicewriter.writerow({"count": j+1, "value": mean(random.choice(dicefaces) for _ in range(self.die))})

    def plotter(self):
        with open("rolls.csv") as record:
            diceread = csv.DictReader(record)
            dicevals = []
            for row in diceread:
                dicevals.append(float(row["value"]))
            plt.hist(dicevals, align='left', bins=15)

            plt.xlabel("Dice Rolls")
            plt.ylabel("Frequency")
            plt.title(f"Plot of {self.rolls} dice rolls of {self.die} {self.sides}-sided dice")
            plt.xlim(0, 1+(self.sides))

            dicemean = mean(dicevals)
            dicestd = stdev(dicevals)
            if abs(3.5 - dicemean) <= 0.05:
                print(f"Mean is {dicemean}, quite close to theoretical 3.5")
            else:
                print(f"Mean is {dicemean}, not so close to theoretical 3.5")
            
            if abs(0.76 - dicestd) <= 0.005:
                print(f"Standard Deviation is {dicestd}, quite close to theoretical 0.76")
            else:
                print(f"Standard Deviation is {dicestd}, not so close to theoretical 0.76")

            plt.show()

while True:
    droll = int(input("How many rolls? "))
    ddie = int(input("How many di(c)e? "))
    dsides = int(input("How many sides? "))

    if droll>0 and ddie>0 and dsides>0:
        break

dice1 = Dice(droll, die=ddie, sides=dsides)
dice1.game()
dice1.plotter()