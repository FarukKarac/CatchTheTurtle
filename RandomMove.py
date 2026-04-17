import turtle
import random
import time

def countdown(seconds):
    timer_pen.clear()
    if seconds > 0:
        timer_pen.write(f"Time:{seconds}", align="center", font=("Arial", 18, "normal"))
        # Schedule the next call in 1000ms (1 second)
        screen.ontimer(lambda: countdown(seconds - 1), 1000)
    else:
        timer_pen.write("Game Over!", align="center", font=("Arial", 18, "bold"))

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
def catch(x, y):
    global score
    score += 1

    score_pen.clear()
    score_pen.write(f"Score:{score}", align="center", font=("Arial", 18, "normal"))

    # Generate random position
    yeni_x = random.randint(-200, 200)
    yeni_y = random.randint(-200, 200)

    # Hide and move
    turtle_pen.hideturtle()
    turtle_pen.goto(yeni_x, yeni_y)
    time.sleep(0.5)  # Wait half a second while hidden

    # Show
    turtle_pen.showturtle()
    time.sleep(0.5)  # Wait half a second while shown

turtle_pen.onclick(catch)

screen.mainloop()