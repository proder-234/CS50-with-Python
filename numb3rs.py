import re

def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    try:
        pattern= r"^(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])\.(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])\.(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])\.(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]||[0-9])$"

        if re.match(pattern, ip):
            return True

        else:
            return False

    except (TypeError, ValueError):
        return False


if __name__ == "__main__":
    main()
