import sys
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

    new_data = []

    with open(file_name, "r") as file:
        reader = csv.reader(file)
        header = next(reader)
        data = [row for row in reader]

        for row in data:
             if ',' in row[0]:
                last, first = row[0].split(", ")
                house = row[1]
                new_data.append([first, last, house])

    with open(file2_name, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["first", "last", "house"])
        writer.writerows(new_data)   

except FileNotFoundError:
    sys.exit(f"Could not read {sys.argv[1]}")
