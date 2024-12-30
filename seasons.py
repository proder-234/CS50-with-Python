from datetime import datetime
import inflect
import operator
import sys
import re

def main():
    birthdate = input("Date of Birth: ")
    seasons(birthdate)
    print(seasons(birthdate))

def seasons(birthdate_input):

    p = inflect.engine()

    total_time = datetime.today().date()

    if re.match(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$", birthdate_input):
        birth_date = datetime.strptime(birthdate_input, "%Y-%m-%d").date()
        
    else:
        raise ValueError("Invalid date")

    duration = operator.__sub__(total_time, birth_date)

    total_minutes = duration.total_seconds() / 60

    words = p.number_to_words(int(total_minutes), andword="").capitalize()

    return(f"{words} minutes")

if __name__ == "__main__":
    main()
