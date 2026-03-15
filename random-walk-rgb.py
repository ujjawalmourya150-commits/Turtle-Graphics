import turtle as t
from random import choice,randint
tim = t.Turtle()
tim.shape("turtle")
tim.speed("fastest")
direction = [90,0,182,46]
tim.pensize(20)
t.colormode(255)
def random_color():
    r = randint(0,255)
    g = randint(0,255)
    b = randint(0,255)
    random_colour = (r,g,b)
    return random_colour
for _ in range(200):
    tim.forward(30)
    tim.color(random_color())
    tim.setheading(choice(direction))

screen = t.Screen()
screen.exitonclick()