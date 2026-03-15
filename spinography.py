import turtle as t
from random import choice,randint
tim = t.Turtle()
tim.speed("fastest")
t.colormode(255)
def random_color():
    r = randint(0,255)
    g = randint(0,255)
    b = randint(0,255)
    random_colour = (r,g,b)
    return random_colour

def spinography(size_of_gap):
    for _ in range(int(360 / size_of_gap)):
        tim.circle(100)
        tim.color(random_color())
        tim.setheading(tim.heading() + size_of_gap)
spinography(5)

screen = t.Screen()
screen.exitonclick()