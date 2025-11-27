import turtle
import math

Len = 22

def move(Ele):
    angle = math.atan(Ele.velocity[1]/Ele.velocity[0])
    speed = vecLen(Ele.velocity)
    
class electron:
    charge = -1.6 * math.pow(10,-19)
    velocity = [0, 0]
    
    def velocity():
        return velocity
        
    def Electron(X,Y,V):
        Ele = turtle.Turtle()
        Ele.color("blue")
        Ele.shape("circle")
        Ele.sety(Y)
        Ele.setx(X)
        velocity = V
        Ele.showturtle()
    
def vecLen(V):
    return math.sqrt(v[0]*v[0] + v[1]*v[1])

def F(q1,q2,r1,r2):
    r3 = [r2[0] - r1[0], r2[1] - r1[1]]
    cal = q1*q2*8.987*math.pow(10,9)/math.pow(vecLen(r3), 3)
    f = [cal * r3[0], cal * r3[1]]
    return f

def makeLattice(screen, walk):
    walk.speed(0)
    walk.write("O", font = ("Verdana", 10, "normal"))
    walk.penup()
    turtle.tracer(0)
    ran = 16
    for i in range(-1*ran, ran):  
        walk.sety(i * Len)
        for j in range(-1*ran, ran):  
            walk.setx(j * Len)
            walk.dot()
    walk.setx(0)
    walk.sety(0)
    turtle.tracer(1)
    walk.hideturtle()


### Main

screen = turtle.Screen()
screen.setup(width=1200, height=1200)
walk = turtle.Turtle()
makeLattice(screen, walk)
ele = Electron(4,4,[0, 0])






