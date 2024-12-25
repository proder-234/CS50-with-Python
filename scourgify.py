import sys
from tabulate import tabulate
import csv

try:
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    if sys.argv[1][-4:] != ".csv":
        sys.exit("Not a CSV file")

    file_name = sys.argv[1]
    file2_name = sys.argv[2]

    with open(file_name, "r") as file:
        reader = csv.reader(file)
        header = next(reader)
        data = [row for row in reader]

        for row in data:
            parts = row[0].split(", ")
            row[0] = f"{parts[1]}, {parts[0]}"


    with open(file2_name, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(data)

except FileNotFoundError:
    sys.exit(f"Could not read {sys.argv[1]}")
