import re

def main():
    print(convert(input("Hours: ")))

def convert(s):
    s = s.strip()

    matches = re.search(r'\s*(2[0-3]|1[0-9]|[0-9]):?([0-5][0-9])?\s*(AM|PM)\s*to\s*(2[0-3]|1[0-9]|[0-9]):?([0-5][0-9])?\s*(AM|PM)\s*', s)

    if matches:
        hour1, minute1, period1 = matches.group(1), matches.group(2), matches.group(3)
        hour2, minute2, period2 = matches.group(4), matches.group(5), matches.group(6)

        hours1 = convert_to_24hr(hour1, period1)
        hours2 = convert_to_24hr(hour2, period2)

        minute1 = minute1 if minute1 else "00"
        minute2 = minute2 if minute2 else "00"

        return f"{hours1}:{minute1} to {hours2}:{minute2}"
    
    raise ValueError("ValueError")


def convert_to_24hr(hour, period):
    hour = int(hour)
    if period == "AM":
        if hour == 12:
            return "00"
        else:
            return f"{hour:02}"
    elif period == "PM":
        if hour == 12:
            return f"{hour:02}"
        else:
            return f"{hour + 12:02}"

if __name__ == "__main__":
    main()
