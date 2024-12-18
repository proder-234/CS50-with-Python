grocery = {}

while True:
    try:
        item = input("Item: ").upper()

        if item in grocery:
            grocery[item] += 1
        else:
            grocery[item] = 1

    except EOFError:
        break

for item in sorted(grocery.keys()):
    print(f"\n{grocery[item]} {item}")

