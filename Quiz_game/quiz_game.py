print("Welcome to my computer Quiz!")

playing = input("Do you want to play? ")

if playing.lower() != 'yes':
    print("Okey as your wish!!!!")
    quit()

questions = [
    "What does CPU stand for?",
    "What does RAM stand for?",
    "What does OS stand for?",
    "Which key is used to delete characters to the left of the cursor?",
    "What does USB stand for?",
    "What is the brain of the computer called? (Short form)",
    "What does GUI stand for?",
    "Which device is used to point and click on a computer screen?",
    "What is the main circuit board of a computer called?",
    "What does WWW stand for?"
]

answers = [
    "Central Processing Unit",
    "Random Access Memory",
    "Operating System",
    "Backspace",
    "Universal Serial Bus",
    "CPU",
    "Graphical User Interface",
    "Mouse",
    "Motherboard",
    "World Wide Web"
]

score = 0


for question, answer in zip(questions, answers):
    user_answer = input(question + " ")

    if user_answer.strip().lower() == answer.strip().lower():
        score += 1
        print("Correct, Moving to next question!")
    else:
        print("Incorrect, correct answer is", answer)
    
    print()


print("Hurray!! You scored", score)
print(f"You got {(score/10) * 100}%")