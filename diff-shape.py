import turtle as t
from random import choice
tim = t.Turtle()
colour = ["brown","orange red","indigo","green yellow","pale violet red","powder blue","yellow"]


def draw_shape(num_side):
    tim.color(choice(colour))
    angle = 360 / num_side
    for _ in range(num_side):
        tim.forward(100)
        tim.right(angle)
for shape in range(3,11):
    draw_shape(shape)


screen = t.Screen()
screen.exitonclick()