amount = 50
print("Amount Due:", amount)
cash = int(input("Insert coin: "))

while cash < amount:
    if cash in [5,10,25]:
        amount -= cash
    print("Amount Due:", amount)
    cash = int(input("Insert coin: "))

print("Change owed:", cash - amount)
