import turtle

t = turtle.Turtle()
s = turtle.Screen()

s.bgcolor("black")

t.speed("fastest")
t.hideturtle()

c = ["red", "orange", "yellow", "blue", "green", "purple"]

for x in range(300):
    t.pencolor(c[x % len(c)])
    t.width(2)
    t.forward(x*2)
    t.left(59)

turtle.done()