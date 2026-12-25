import turtle

screen = turtle.Screen()
screen.bgcolor("black")

# Setup of turtle for the text

tirkamaan = turtle.Turtle()
tirkamaan.hideturtle()
tirkamaan.penup()
tirkamaan.goto(0, 150)
tirkamaan.pendown()

style = ("Harrington", 30, "bold")

tirkamaan.color("red")
tirkamaan.write("Merry", font=style, align='center')

tirkamaan.penup()
tirkamaan.goto(0, 110)
tirkamaan.pendown()
tirkamaan.color("green")
tirkamaan.write("Christmas", font=style, align='center')

def draw_triangle(trikon, size, color):
    trikon.color(color)
    trikon.begin_fill()
    for i in range(3):
        trikon.forward(size)
        trikon.left(120)
    trikon.end_fill()

pedh = turtle.Turtle()
pedh.hideturtle()
pedh.penup()
pedh.goto(0, 0)     # Position of the tree under the text
pedh.pendown()

size = 100
for i in range(2):
    pedh.penup()
    pedh.goto(-size / 2, pedh.ycor() - size / 2)
    pedh.pendown()
    draw_triangle(pedh, size, "green")
    size += 40

pedh.penup()
pedh.goto(-10, -120)
pedh.pendown()
pedh.color("brown")
pedh.fillcolor("brown")
pedh.begin_fill()
for _ in range(2):
    pedh.forward(20)
    pedh.right(90)
    pedh.forward(40)
    pedh.right(90)
pedh.end_fill()

def draw_star(tara, size, color):
    tara.color(color)
    for _ in range(5):
        tara.forward(size)
        tara.right(144)

tara = turtle.Turtle()
tara.hideturtle()
tara.penup()
tara.goto(-10, 50)
tara.pendown()
draw_star(tara, 20, "yellow")

position_and_colors = [
    ((-10, -157), "red"),
    ((10, -157), "blue"),
    ((-50, -50), "red"),
    ((50, -50), "purple"),
    ((-70, -120), "white"),
    ((70, -120), "orange"),
    ((0, -160), "yellow")
]

ornaments = turtle.Turtle()
ornaments.hideturtle()

for position, color in position_and_colors:
    ornaments.penup()
    ornaments.goto(position)
    ornaments.pendown()
    ornaments.dot(10, color)

turtle.done()
