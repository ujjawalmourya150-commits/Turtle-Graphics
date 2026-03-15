import turtle as t
from random import choice
tim = t.Turtle()
tim.shape("turtle")
tim.speed("fastest")
colour = ["brown","orange red","indigo","green yellow","pale violet red","powder blue","yellow"]
direction = [90,0,182,46]
tim.pensize(20)

for _ in range(200):
    tim.forward(30)
    tim.color(choice(colour))
    tim.setheading(choice(direction))

screen = t.Screen()
screen.exitonclick()