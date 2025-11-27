
import numpy as np
import matplotlib.pyplot as plt
import math

Pi = math.pi

str = "leftSum"
numOfRects = 10000000

def DigitsAfterDecimal(num, digits):
    inte = int(num * math.pow(10,digits))
    deci = inte/math.pow(10,digits)
    return deci
    
def partitionLen(lista):
    return lista[1] - lista[0]

def midPointRule(lista):
    return (lista[0] + lista[1])/2

def createPartition(lista, n):  # n is the number of rectanges nh = b-a
    Partition = []
    h = (lista[1] - lista[0]) / n
    for i in range(n):
        arr = []
        arr.append(lista[0] + i*h)
        arr.append(lista[0] + (i+1)*h)
        Partition.append(arr)
    return Partition

def f(x):
    return (np.sin(x)* np.sin(x) * x)

def g(x):
    return x

# stri belongs to --> [leftSum, rightSum] leave this default is left sum
def integralFxReimannSum(lista, n, stri): 
    k = 0
    if (stri == "rightSum"):
        k = 1
    Partition = createPartition(lista, n)
    sol = 0
    for x in Partition:
        sol += partitionLen(x)*f(midPointRule(x)) 

    return DigitsAfterDecimal(sol,9)

def plotPolarFr():
    theta = np.linspace(0, np.pi, 1000)
    Fr = np.abs(2 * np.sin(theta) * np.sin(theta)* np.sin(theta))
    # Create polar plot
    plt.figure(figsize=(6, 6))  # Square figure
    plt.subplot(111, polar=True) 
    plt.plot(theta, Fr)
    plt.title('Polar Plot heading')
    plt.show()


def plotFx(a, b, c):
    x = np.linspace(a, b, c)
    y1 = f(x)
    plt.plot(x, y1, label='f(x)')
    plt.xlabel('x')
    plt.ylabel('f(x)')
    plt.title('Plot of f(x)')
    plt.legend()
    plt.grid(True)
    plt.show() 
    

def main():
    a = float(input("Enter lower limit of integration: "))
    b = float(input("Enter upper limit of integratoin: "))

    #print(createPartition([a,b], 10))
    print(integralFxReimannSum([a, b], numOfRects, str))
    #plotFx(-3, 3, numOfRects)
    #plotPolarFr()

if _name_ == "_main_":
    main()