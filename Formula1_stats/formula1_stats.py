import requests

BASE_URL = 'http://api.jolpi.ca/ergast/f1/'

def take_input():
    while True:
        drivers_or_teams = input("Enter d for drivers, c for constructors? ").strip().lower()

        if drivers_or_teams in ('d', 'c'):
            break
        else:
            print("Invalid input print d for drivers standings and c for constructors standings? Try again\n")
            continue

    while True:
        year = input("Which year standings do you want to see (From 1950 to 2026) Enter the year? ").strip()

        if year.isdigit():
            year = int(year)
            if 1950 <= year <= 2026:
                break
            else:
                print("Enter a valid year (from 1950 to 2026)? Try again!! ")
                continue
        else:
            print("Enter valid input, the input should be a year, Try again!! ")
            continue

    return drivers_or_teams, year


def print_standings(standings, year, d_or_c):

    if d_or_c == 'DriverStandings':
        d_or_c = 'Drivers'
    else:
        d_or_c = 'Constructors'

    print(f"\nThe {d_or_c} standings of {year} is : ")

    print(f"\nsl no.\t\t{d_or_c} name\n")
    for i, driver_name in enumerate(standings):
        print(f'{i + 1}\t\t{driver_name}')

    print()
    

def get_standing(year, driver_or_constructor):
    print("Wait a second we are getting the data from server.........")
    standings_lst = []
    
    try:
        data = requests.get(
            BASE_URL + f'{year}/{driver_or_constructor.lower()}'
            ).json()['MRData']['StandingsTable']["StandingsLists"]
        if not data:
            print("This season doesn't have standings...")
            return

        data = data[0][driver_or_constructor]
        if not data:
            print("This season doesn't have standings...")
            return
    except Exception as e:
        print("\nSomething went wrong.")
        print(e)
        quit()
        
    # print(data[0]['Driver']['givenName'])

    for standings in data:
        if driver_or_constructor == 'DriverStandings':
            name = standings['Driver']['givenName'] + ' ' + standings['Driver']['familyName']
        else:
            name = standings['Constructor']['name']
        standings_lst.append(name)

    print_standings(standings_lst, year, driver_or_constructor)

def starting_messages():
    print("\nWelcome to formula1 stats info: ")
    print("\nHere you can check the stats of drivers standing and constructors standing from the year 1950 to 2026")
    print("so which stats do you want to check (drivers or constructors)?\n")


def main():
    starting_messages()
    drivers_or_teams, year = take_input()

    if drivers_or_teams == 'c':
        drivers_or_teams = 'ConstructorStandings'
    else:
        drivers_or_teams = 'DriverStandings'

    get_standing(year, drivers_or_teams)

main()