import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    try:
        if valid := re.search(r"^[03-9]?[0-9]+\.[6-9]?[0-9]+\.[6-9]?[0-9]+\.[0-9]", ip):
            return True
        else:
            False
    except ValueError:
        sys.exit("Invalid input")






if __name__ == "__main__":
    main()
