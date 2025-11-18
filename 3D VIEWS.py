from turtle import *
from colorsys import *
setposition(50, -50)
speed(0)
bgcolor("black")
pensize(3)
n=100
h=0
for i in range(110):
    for i in range(5):
        color(hsv_to_rgb(h,1,1,))
        h += 0.002
        circle(40+i*5,90)
        forward(250)
        left(90)
        rt(10)
        hideturtle()
        done