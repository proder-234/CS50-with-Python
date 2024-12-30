from datetime import date
import inflect
import operator
import sys
import re

def main():
    birthdate = input("Date of Birth: ")
    try:
        print(seasons(birthdate))

    except ValueError:
        sys.exit("Invalid date")


def valid_input(birthdate):
    if re.match(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$", birthdate):
        year, month, day= birthdate.split("-")
        birth_date= date(int(year), int(month), int(day))
        return birth_date

    else:
        raise ValueError("Invalid date")


def seasons(birthdate_input):
    total_time = date.today()
    birth_date= valid_input(birthdate_input)
    duration = operator.__sub__(total_time, birth_date)
    total_minutes = duration.days * 24 * 60
    return num_to_word(total_minutes)

def num_to_word(minutes):
    p = inflect.engine()
    words = p.number_to_words(int(minutes), andword="").capitalize()
    return(f"{words} minutes")

if __name__ == "__main__":
    main()
