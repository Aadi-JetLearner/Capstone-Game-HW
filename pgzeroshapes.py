# import pgzrun
# import turtle
# t= turtle.Turtle()
# s= turtle.Screen()
# s.setup(width = 500, height =500)
# s.bgcolor("Yellow")
# t.shape("square")
# t.setheading(90)
# pgzrun.go()
# t.forward(100)
# t.right(90)
# t.forward(100)
# t.right(90)
# t.forward(100)
# t.right(90)
# t.forward(100)
# pgzrun.go()

import turtle
import time

def draw_square(t, size):
    for _ in range(4):
        t.forward(size)
        t.right(90)

screen = turtle.Screen()
screen.title("Moving Square with Turtle")
screen.bgcolor("white")

square = turtle.Turtle()
square.shape("square")
square.shapesize(stretch_wid=2, stretch_len=2)
square.speed(1)
square_size = 50
x, y = -200, 0

square.penup()
square.goto(x, y)
square.pendown()

try:
    while True:  
        square.clear()
        draw_square(square, square_size)
        x += 10
        if x > 200:
            x = -200
        square.penup()
        square.goto(x, y)
        square.pendown()
        time.sleep(0.1)

except turtle.Terminator:
    print("Turtle graphics window closed.")


# def move_up():
#     y = square.ycor()
#     square.sety(y + 20)

# def move_down():
#     y = square.ycor()
#     square.sety(y - 20)

# def move_left():
#     x = square.xcor()
#     square.setx(x - 20)

# def move_right():
#     x = square.xcor()
#     square.setx(x + 20)


# # screen.listen()
# # screen.onkey(move_up, "w")
# # screen.onkey(move_down, "s")
# # screen.onkey(move_left, "a")
# # screen.onkey(move_right, "d")


# screen.mainloop()

