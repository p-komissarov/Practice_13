import turtle

COLORS = ["red", "green", "blue", "orange", "purple", "yellow"]

def circle(x, y, radius, color):

    turtle.penup()
    turtle.goto(x, y - radius)
    turtle.pendown()
    turtle.color(color)
    turtle.begin_fill()
    turtle.circle(radius)
    turtle.end_fill()

def square(x, y, size, color):

    turtle.penup()
    turtle.goto(x - size/2, y - size/2)
    turtle.pendown()
    turtle.color(color)
    turtle.begin_fill()
    for i in range(4):
        turtle.forward(size)
        turtle.left(90)
    turtle.end_fill()

def triangle(x, y, size, color):

    turtle.penup()
    turtle.goto(x, y - size/2)
    turtle.pendown()
    turtle.color(color)
    turtle.begin_fill()
    for i in range(3):
        turtle.forward(size)
        turtle.left(120)
    turtle.end_fill()

def ornament():

    turtle.speed(0)
    turtle.hideturtle()

    for i in range(-200, 201, 100):
        circle(i, 0, 40, COLORS[i // 100])
        square(i, 80, 60, COLORS[(i // 100 + 1)])
        triangle(i, -80, 60, COLORS[(i // 100 + 2)])

    turtle.done()

if __name__ == "__main__":
    ornament()