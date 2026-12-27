import random

def roll():
    min_value = 1
    max_value = 6

    return random.randint(min_value, max_value)


while True:
    players = input("Enter number of players (Between => 2 - 4) or q for quit :")

    if players.lower() == 'q':
        quit()

    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print("Must be between 2 and 4")
    else:
        print("Invalid input, try again")


max_score = 50
players_score = [0 for _ in range(players)]

print(players_score)


while max(players_score) < max_score:

    for player_idx in range(players):
        print("\nPlayer", player_idx + 1, "turn has just started!\n")
        current_score = 0

        while True:
            should_roll = input("Would you like to roll (y)? ")

            if should_roll.lower() != 'y':
                break


            value = roll()

            if value == 1:
                print("You rolled a 1. Turn done!!")
                current_score = 0
                break
            else:
                current_score += value
                print("You rolled a : ", value)

            print("Your score is :", current_score)

        players_score[player_idx] += current_score
        print("Your total score is:", players_score[player_idx])

        if players_score[player_idx] >= max_score:
            print(f"Player {player_idx + 1} wins!")
            break
