import sys
import os

if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

if sys.argv[1][-3:] != ".py":
    sys.exit("Not a Python file")

file_name = sys.argv[1]
if not os.path.exists(file_name):
    sys.exit("File does not exist")

with open(file_name, "r") as file:
    count = 0
    for line in file:
        line = line.lstrip()
        if line and not line.startswith("#"):
            count += 1

print(count)
