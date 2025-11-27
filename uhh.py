
import math

list1=list()
list2=list()
list3=list()


def newtonsmethod(num, root):
    for jj in range(10):
        if jj == 0:
            x = 1
        f = x**root - num
        g = root*(x**(root-1))
        x = x - (f/g)
    return x

ss=newtonsmethod(2,2)
for q in range(2,101):
  for p in range(q+1,2*q):
    k=abs(ss-(p/q))
    list1.append(k)
    list2.append(p)
    list3.append(q)

for t in list1:
    l=2
    if(t<l):
        l=t


j=list1.index(l)
print(list2[j],list3[j])





     

