import random
from turtle import Turtle , Screen
sam=Turtle()
tom=Turtle()
window=Screen()
window.setup(width=800 , height=800)
window.bgcolor("black")
sam.shape("turtle")
sam.color("white")
sam.speed(100)
sam.pensize(3)

tom.shape("turtle")
tom.color("orange")
tom.speed(100)
tom.pensize(3)

my_angles=[0,90,180,270]
my_distances=[20,30,40,50,70,80,90,100]
name=window.textinput("user name " ,"ما هو اسمك :")
sam.write(f"hello, {name}" ,font=("Arial",25,"normal"),align="center")
sam.penup()
sam.goto(-300,300)
sam.pendown()
sam.hideturtle()
tom.hideturtle()
window.exitonclick()