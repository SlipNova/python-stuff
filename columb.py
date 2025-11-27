import math

p = -1.6 * math.pow(10, -19)

def vecLen(V):
    return math.sqrt(V[0] * V[0] + V[1] * V[1])

def Force(q1, q2, r1, r2):
    r3 = [r2[0] - r1[0], r2[1] - r1[1]]
    cal = q1 * q2 * 8.987 * math.pow(10, 9) / math.pow(vecLen(r3), 3)
    f = [cal * r3[0], cal * r3[1]]
    return f


t = input("Enter charges yourself(y/n): ")
if (t == "y"):
    n1 = int(input("N1 = "))
    r1x = int(input("r1x = "))
    r1y = int(input("r1y = "))

    n2 = int(input("N2 = "))
    r2x = int(input("r2x = "))
    r2y = int(input("r2y = "))

    r1 = [r1x, r1y]
    r2 = [r2x, r2y]

    q1 = n1 * p
    q2 = n2 * p

    print(Force(q1, q2, r1, r2))
elif (t == "n"):
    q1 = float(input("q1 = "))
    r1x = int(input("r1x = "))
    r1y = int(input("r1y = "))
    
    q2 = float(input("q2 = "))
    r2x = int(input("r2x = "))
    r2y = int(input("r2y = "))
    

    r1 = [r1x, r1y]
    r2 = [r2x, r2y]
    
    print(Force(q1, q2, r1, r2))
else:
    print("Enter valid response next time.")
