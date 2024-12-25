import sys
from tabulate import tabulate
import csv

try:
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    if sys.argv[1][-4:] != ".csv":
        sys.exit("Not a CSV file")

    file_name = sys.argv[1]

    with open(file_name, "r") as file:
        header = next(csv.reader(file))
        data = [row for row in csv.reader(file)]

        table = tabulate(data, header, tablefmt="pretty")
        print(table)

except FileNotFoundError:
    sys.exit("File does not exist")
