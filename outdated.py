month_key = {
    "January": 1,
    "February": 2,
    "March": 3,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September": 9,
    "October": 10,
    "November": 11,
    "December": 12
}

while True:
    try:
        date = input("Date: ")
        if '/' in date:
            month, day, year = date.split('/')
            month_num = int(month)
            day = int(day)
            year = int(year)

            if month_num < 1 or month_num > 12 or day < 1 or day > 31:
                continue

        else:
            if ',' not in date:
                continue

            month, day, year = date.split(' ')
            month = month.capitalize()
            day = int(day.rstrip(','))
            year = int(year)

            if month not in month_key:
                continue
            month_num = month_key[month]

            if day < 1 or day > 31:
                continue

        print(f"{year}-{month_num:02}-{day:02}")
        break

    except ValueError:
        continue

