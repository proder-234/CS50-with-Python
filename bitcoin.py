import sys
import requests

try:
    if len(sys.argv) < 2:
        sys.exit("Missing command-line argument")

    response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
    data = response.json()
    value = data['bpi']['USD']['rate'].replace(',', '')

    amount = float(sys.argv[1])
    total_value = amount * float(value)

    print(f"${total_value:,.4f}")

except ValueError:
    sys.exit("Command-line argument is not a number")

except requests.RequestException:
    sys.exit("Request failed")
