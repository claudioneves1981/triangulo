import turtle
import colorsys
import time

t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("black")
turtle.tracer(1)
t.speed(0)
t.hideturtle()

for i in range(135):
    t.pencolor(colorsys.hsv_to_rgb(0.55+(i/1350),0.9,0.8))
    t.width(i/50+1)
    t.fd(i*2)
    t.lt(120)
    t.fd(i)
    t.lt(1)
    time.sleep(0.0015)

