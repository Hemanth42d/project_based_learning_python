from random import randint

random_number = randint(0, 100)

# print(random_number)

playing = input("Do you want to play the guessing game? ")

if playing.lower() != 'yes':
    quit()



while True:
    user_number = input("Guess the number: (lies in between 0 and 100) ")

    if user_number.isdigit():
        user_number = int(user_number)
    else:
        print("Please enter a valid number!")
        continue

    if user_number == random_number:
        print("Hurray that's the number, You got it!!!")
        break
    elif user_number < random_number:
        print("Too low!")
    else:
        print("Too high!")
        
    play_again = input("Do you want to guess again, enter y or n? ")
    
    if play_again.lower() != 'y':
        print("Okay we are quitting!!!")
        break


