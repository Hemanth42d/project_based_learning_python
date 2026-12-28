import turtle
import random

WIDTH, HEIGHT = 500, 500
COLORS = ['red', 'cyan', 'green', 'blue', 'orange', 'yellow', 'white', 'purple', 'pink', 'brown']

def get_number_of_racers():
    racers = 0
    while True:
        racers = input("Enter number of racers in between (2 - 10): ")
        if racers.isdigit():
            racers = int(racers)
        else:
            print("Invalid input, Try again!!")
            continue

        if 2 <= racers <= 10:
            return racers
        else:
            print("Racers number should lie in between (2 - 10), Try again!!")


def declare_race_winner(idx, colors):
    screen = turtle.Screen()
    screen.clearscreen() 
    screen.bgcolor("black")

    writer = turtle.Turtle()
    writer.hideturtle()
    writer.penup()
    writer.goto(0, 0)
    writer.color(colors[idx])
    writer.write(
        f"Winner: Turtle #{idx + 1} ({colors[idx]})",
        align="center",
        font=("Arial", 18, "bold")
    )

def race(colors):
    turtles = create_turtles(colors)

    while True:
        for idx, racer in enumerate(turtles):
            distance = random.randrange(1, 20)
            racer.forward(distance)

            x, y = racer.pos()

            if y >= HEIGHT // 2 - 20:
                declare_race_winner(idx, colors)
                return colors[idx], idx



def create_turtles(colors):
    turtles = []
    spacingx = WIDTH // (len(colors) + 1)

    start_line = turtle.Turtle()
    start_line.color('violet')
    start_line.penup()
    start_line.setpos(-WIDTH//2 + 20, -HEIGHT//2 + 20)
    start_line.pendown()
    start_line.shape('arrow')
    start_line.forward(WIDTH//2 + WIDTH//2 - 40)

    end_line = turtle.Turtle()
    end_line.color('violet')
    end_line.penup()
    end_line.setpos(-WIDTH//2 + 20, HEIGHT//2 - 20)
    end_line.pendown()
    end_line.shape('arrow')
    end_line.forward(WIDTH//2 + WIDTH//2 - 40)


    for i, color in enumerate(colors):
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape("turtle")
        racer.left(90)
        racer.penup()
        racer.setpos(-WIDTH//2 + (i + 1) * spacingx, -HEIGHT//2 + 20)
        racer.pendown()
        turtles.append(racer)

    return turtles


def init_turtle():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("Turtle Racing!")
    screen.bgcolor('black')

racers = get_number_of_racers()
init_turtle()

random.shuffle(COLORS)
colors = COLORS[:racers]

winner, winner_idx = race(colors)
print(f"The winner is turtle with color: {winner}.\nHe started at position number {winner_idx + 1} from left")
turtle.done()