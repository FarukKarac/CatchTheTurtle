import turtle
import random

game_active = True

def countdown(seconds):
    global game_active
    timer_pen.clear()
    if seconds > 0:
        timer_pen.write(f"Time:{seconds}", align="center", font=("Arial", 18, "normal"))
        screen.ontimer(lambda: countdown(seconds - 1), 1000)
    else:
        game_active = False # Tells move_turtle to stop
        timer_pen.write("Game Over!", align="center", font=("Arial", 18, "bold"))
        turtle_pen.hideturtle()

# Setup Screen and Timer
screen = turtle.Screen()
screen.setup(600,600)
screen.bgcolor("light blue")
screen.title("Pyhton Turtle Graphics")
timer_pen = turtle.Turtle()
timer_pen.penup()
timer_pen.hideturtle()
timer_pen.goto(0,230)
countdown(20) # Start 20-second timer

# --- Scoreboard ---
score = 0
score_pen = turtle.Turtle()
score_pen.hideturtle()
score_pen.penup()
score_pen.goto(0, 260)
score_pen.write(f"Score:{score}", align="center", font=("Arial", 18, "normal"))

# Setup Turtle Shape
turtle_pen = turtle.Turtle()
turtle_pen.shape("turtle")
turtle_pen.penup()  # Lift pen to move without drawing lines

# Function to execute on click
def move_turtle():
    if not game_active:
        return  # Stop the loop if game is over
    # Clear the previous position and jump to a new one
    turtle_pen.hideturtle()
    new_x = random.randint(-200, 200)
    new_y = random.randint(-200, 200)
    turtle_pen.goto(new_x, new_y)
    turtle_pen.showturtle()

    # This tells the screen: "Run move_turtle again in 1000ms (1 second)"
    # This replaces your 'while True' loop!
    turtle.ontimer(move_turtle, 1000)

def catch(x,y):
    global score
    score += 1
    score_pen.clear()
    score_pen.write(f"Score:{score}", align="center", font=("Arial", 18, "normal"))

    # Optional: Teleport immediately when clicked so they can't double-click
    turtle_pen.hideturtle()
    new_x = random.randint(-200, 200)
    new_y = random.randint(-200, 200)
    turtle_pen.goto(new_x, new_y)
    turtle_pen.showturtle()

# Start the movement cycle
move_turtle()

# Set up the click listener
turtle_pen.onclick(catch)

screen.mainloop()