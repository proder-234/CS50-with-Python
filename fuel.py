while True:
    try:
        fraction = input("Fraction: ")
        x, y = fraction.split("/")
        x = int(x)
        y = int(y)

        if y == 0:
            continue

        result = (x / y) * 100

        if result >= 99 and result <= 100:
            print("F")
        elif result <= 1:
            print("E")
        elif result >100:
            continue
        else:
            print(f"{result:.0f}%")
        break

    except ZeroDivisionError:
        continue
    except ValueError:
        continue
