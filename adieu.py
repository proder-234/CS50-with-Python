import inflect

p = inflect.engine()

names_list = []

while True:
    try:
        text = input("Name: ")

        names_list.append(text)

    except EOFError:
        print("\t")
        break

output = p.join(names_list)

print("Adieu, adieu, to", output)
