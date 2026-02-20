import turtle

turtle.bgcolor("green")
turtle.pendown()
for i in range(3):
    turtle.forward(100)
    turtle.right(120)
turtle.penup()

turtle.forward(200)
turtle.pendown()
turtle.pencolor("Red")
for i in range(2):
    turtle.forward(100)
    turtle.right(90)
    turtle.forward(20)
    turtle.right(90)
turtle.penup()
turtle.left(180)
turtle.forward(300)
turtle.pendown()
turtle.pencolor("Blue")
for i in range(6):
    turtle.forward(100)
    turtle.left(60)