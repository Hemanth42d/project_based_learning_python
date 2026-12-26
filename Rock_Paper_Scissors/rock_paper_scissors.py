import random

game_choices = ['rock', 'paper', 'scissors']


playing = input("Do you want to play (yes or no)? ")

if playing.lower() != 'yes':
    quit()


user_score = 0
computer_score = 0

#       user -> rock and computer -> scissors       user wins
#       user -> rock and computer -> paper          computer wins
#       user -> paper and computer -> scissors      computer wins
#       user -> paper and computer -> rock          user wins
#       user -> scissors and computer -> rock       computer wins
#       user -> scissors and computer -> paper      user wins


while True:
    computer_choice = random.choice(game_choices)
    user_choice = input("Enter your option among (rock paper scissors)!! ")

    if user_choice not in ['rock', 'paper', 'scissors']:
        print("Wrong choice, choose among the three (rock, paper, scissors)!!")
    else:
        print(f'you choose : {user_choice}\nComputer choice: {computer_choice}')

        if user_choice.lower() == computer_choice: 
            print("Draw")
        elif user_choice.lower() == 'rock':
            if computer_choice == 'scissors':
                user_score += 1
                print("You won")
            else:
                computer_score += 1
                print("Computer won")
        elif user_choice.lower() == 'paper':
            if computer_choice == 'scissors':
                computer_score += 1
                print("Computer won")
            else:
                user_score += 1
                print("You won")
        elif user_choice.lower() == 'scissors':
            if computer_choice == 'rock':
                computer_score += 1
                print("Computer won")
            else:
                user_score += 1
                print("You won")
    
        play_again = input("Do you want to play again? ")

        if play_again.lower() != 'yes':
            break

print()
print()

if user_score > computer_score:
    print("Hurray!! you won")
elif user_score == computer_score:
    print("It's a tie")
else:
    print("Well tried, But Computer won all the best for next attempt")


print("Your score is : ", user_score)
print("Computer score is : ", computer_score)




