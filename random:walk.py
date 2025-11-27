import turtle
import random
import math

def OneDRandomWalk(n):
    expDist = math.sqrt(n)*6
    Len = 1200/expDist
    screen = turtle.Screen()
    screen.setup(width = 1200, height = 1200)
    walk = turtle.Turtle()
    walk.sety(0)
    walk.setx(0)
    walk.speed(0)
    moves = [-1, 1]
    walk.color("white")
    walk.dot(1200)
    walk.color("black")
    walk.dot()
    for i in range (n):
            t = random.choice(moves)
            if t == 1:
                walk.forward(Len)
            else:
                walk.backward(Len)

            l = int(walk.xcor()/Len)
            if i == n-1:
                walk.color("blue")
                walk.write(str(l), font = ("Verdana", 12, "bold"))
                walk.color("black")
                
    print(int(walk.xcor()/Len))


def TwoDRandomWalk(n):
    expDist = math.sqrt(n)*6
    Len = 1200/expDist
    screen = turtle.Screen()
    screen.setup(width = 1200, height = 1200)
    walk = turtle.Turtle()
    walk.sety(0)
    walk.setx(0)
    walk.speed(0)
    moves = ["r","l","d","u"]
    walk.color("white")
    walk.dot(1200)
    walk.color("black")
    walk.dot()
    for i in range (n):
            t = random.choice(moves)
            if t == "r":
                walk.forward(Len)
            elif t == "l":
                walk.backward(Len)
            elif t == "d":
                walk.right(90)
                walk.forward(Len)
                walk.left(90)
            else:
                walk.left(90)
                walk.forward(Len)
                walk.right(90)
                
            k = int(walk.xcor()/Len)
            l = int(walk.ycor()/Len)
            XCoord = str(k)
            YCoord = str(l)
            Coord = "(" + XCoord + ", " + YCoord + ")"
            if i == n-1:
                walk.color("blue")
                walk.write(Coord, font=("Verdana", 12, "bold"))
                walk.color("black")
    XCoordFinal = str(int(walk.xcor()/Len))
    YCoordFinal = str(int(walk.ycor()/Len))
    CoordFinal = "(" + XCoordFinal + ", " + YCoordFinal + ")"
    print(CoordFinal)

loop = 1
while loop == 1:
    print("\n1: One dimension walk")
    print("2: Two dimension walk")
    print("3: Quit\n")
    t = int(input("Enter your choice: "))
    if t == 1:
       n = int(input("Enter Number of steps your want in your walk: ")) 
       OneDRandomWalk(n)
    elif t == 2:
       n = int(input("Enter Number of steps your want in your walk: ")) 
       TwoDRandomWalk(n)
    elif t == 3:
        loop = 0
    else:
        print("You entered the wrong input")
        print("Try Again")
    
