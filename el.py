
import math

list1=list()
list2=list()
list3=list()

math.comb(3,1)
def taylor(n):
   count=1
   sum=1
   while(count<n):
      sum=sum+math.comb(count,2*count)*(-1/4)**count /(1-2*count) 
      count=count+1

   return sum

for q in range(2,10):
  for p in range(q+1,2*q):
    y=p/q
    k=abs(tarylor(100)-y)
    list1.append(k)
    list2.append(p)
    list3.append(q)

for t in list1:
    l=2
    if(t<l):
        l=t


j=list1.index(l)
print(j)
print(list2[j],list3[j])
print (list1)


     
