import requests

BASE_URL = 'https://api.frankfurter.dev/v2/'

def get_currency_list():
    try:
        response = requests.get(BASE_URL + "currencies", timeout=10)
        response.raise_for_status()
        data = response.json()
    except Exception as error:
        print(f"Could not load currencies: {error}")
        return None

    currency_list = []

    print("Wait we are getting info from server....\n")

    for currency_info in data:
        add_currency = dict()
        currency_name = currency_info['name']
        currency_symbol = currency_info['symbol']
        currency_code = currency_info['iso_code']

        add_currency['name'] = currency_name
        add_currency['code'] = currency_code
        add_currency['symbol'] = currency_symbol

        print(f'{currency_name} - {currency_code} - {currency_symbol}')
        currency_list.append(add_currency)

    return currency_list


def convert_currency(currency_1, currency_2, convert_number):
    try:
        response = requests.get(
            BASE_URL + f"rate/{currency_1}/{currency_2}",
            timeout=10,
        )
        response.raise_for_status()
        convert_info = response.json()
    except Exception as error:
        print(f"Could not get the exchange rate: {error}")
        return

    print(f"\n{convert_number} {convert_info['base']} = {round(convert_info['rate'] * convert_number, 2)} {convert_info['quote']}\n")


def take_inputs():
    currency_1 = input("\nEnter first currency code 1: (From above list)? ").upper().strip()
    currency_2 = input("Enter second currency code 2: (From above list)? ").upper().strip()

    return currency_1, currency_2

def find_currency(code1, code2, currency_list):
    code1 = code1.strip().upper()
    code2 = code2.strip().upper()

    found_code_1 = False
    found_code_2 = False

    for currency in currency_list:
        code = currency["code"].upper()

        if code == code1:
            found_code_1 = True
        if code == code2:
            found_code_2 = True

    return found_code_1 and found_code_2


currency_list = get_currency_list()

if currency_list is None:
    print("Cannot start without the currency list.")
    quit()

while True:
    print("\nSo countries list is shown above look up for the 2 countries you want to compare (make sure it in here) : ")

    code_1, code_2 = take_inputs()

    if not find_currency(code_1, code_2, currency_list):
        print("Invalid code check once again and Try again with correct code")
        continue

    convert_number = input(f"How many {code_1} do you want to convert into {code_2}?\n(only whole numbers not decimals EXample: 120 not 120.5) ")

    if convert_number.isdigit():
        convert_number = int(convert_number)
    else:
        print("Enter a valid number as input")
        continue

    convert_currency(code_1, code_2, convert_number)

    re_convert = input("Do you want to convert once again?? (y for yes or q for quit) ").lower().strip()

    if re_convert == 'y':
        continue
    elif re_convert == 'q':
        break
    else:
        print("Invalid input exiting the conversion....")
        break