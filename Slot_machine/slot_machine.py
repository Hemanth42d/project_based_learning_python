import random


MAX_LINES = 3
MAX_BET = 200
MIN_BET = 1

ROWS = 3
COLS = 3

symbols_count = {
    'A': 2,
    'B': 4,
    'C': 6,
    'D': 8
}


symbols_values = {
    'A': 5,
    'B': 4,
    'C': 3,
    'D': 2
}


def check_winnings(columns, lines, bet, values):
    winnings = 0
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]

            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)

    return winnings, winning_lines



def get_slot_machine_spin(rows, cols, symbols):
    all_symbols = []

    for symbol, symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)

    return columns



def print_slot_machine(columns):
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], end=" | ")
            else:
                print(column[row], end="")
        print()
    print()


def deposit():
    while True:
        amount = input("How much do you want to deposit? $")

        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Enter amount that is greater than $0 ")
        else:
            print("Enter a number please as the input is invalid!!")

    return amount



def get_number_of_lines():
    while True:
        lines = input(f"Enter the number of lines to bet on (1 - {MAX_LINES})? ")
    
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                break
            else:
                print(f"Enter current number of lines between (1 - {MAX_LINES})! ")
        else:
            print("The input is invalid!!, Try again ")
    
    return lines



def get_bet_amount(balance):
    while True:
        bet_amount = input("How much do you want to bet on each line? $")
    
        if bet_amount.isdigit():
            bet_amount = int(bet_amount)
            if MIN_BET <= bet_amount <= MAX_BET:
                break
            else:
                print(f"Enter bet amount lies in between ${MIN_BET} - ${MAX_BET}")
        else:
            print("Enter a number please as the input is invalid!!")
    
    return bet_amount


def spin_game(balance):
    lines = get_number_of_lines()
    
    while True:
        bet_amount = get_bet_amount(balance)
        total_bet_amount = lines * bet_amount
    
        if total_bet_amount > balance:
            print(f"\nYour total bet exceeds current balance.\nyour current balance is : ${balance}")
        else:
            break
    
    print()
    print(f'you are betting ${bet_amount} on {lines} lines.\nTotal bet is equals to: {total_bet_amount} ')
    print()
    
    slots = get_slot_machine_spin(ROWS, COLS, symbols_count)
    print_slot_machine(slots)
    
    winnings, winning_lines = check_winnings(slots, lines, bet_amount, symbols_values)
    print(f"You Won ${winnings}")
    print(f"You won on lines: ", *winning_lines)

    return winnings - total_bet_amount


def main():
    balance = deposit()
    while True:
        if balance == 0:
            print(f"Your balance is ${balance}")
            break
        print(f"Current Balance is: {balance}")
        spin = input("Press Enter to play: (q to quit) ")

        if spin.strip().lower() == 'q':
            break

        balance += spin_game(balance)

    print(f"You left with ${balance}")

main()