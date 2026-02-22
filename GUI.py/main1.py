from turtle import Turtle , Screen

sam=Turtle("turtle")
sam.color("black")
sam.pensize(10)
sam.speed(100)

v=Turtle("turtle")
v.color("deep pink")
v.speed(100)
v.pensize(10)

window=Screen()


sam.left(270)
sam.forward(1)
sam.left(155)
sam.forward(20)

tom=Turtle()
tom.color("white")
tom.pensize(10)
tom.speed(100)


tom.left(270)
tom.forward(1)
tom.left(155)
tom.forward(20)
tom.left(180)
tom.forward(40)
tom.left(50)
tom.forward(10)
for _ in range(300) :
    v.forward(200)
    v.left(222)
    v.forward(200)
    v.left(1)
for _ in range(250) :

    sam.left(222)
    sam.forward(180)
    sam.left(1)
for _ in range(250) :
    tom.forward(100)
    tom.left(222)
    



















window.exitonclick()