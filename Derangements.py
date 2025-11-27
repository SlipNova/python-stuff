def perms(s):
  if len(s)==2:
     x=[s,(s[1]+s[0])]
     return x
  else:
    list1=[]
    for i in range(0,len(s)):
        y= perms(s[0:i]+s[i+1:len(s)])
        for j in y:
            list1.append(s[i]+j)
    return list1

def der(list,str):
  list2= []
  j=len(str)
  k=len(list)
  i=0
  for t in list:
    if comp(t,str)==0:
      list2.append(t)
      
        
  return list2


def comp(str1,str2):
  x=len(str1)
  f=0
  for i in range(x):
    if str1[i]==str2[i]:
      f=1
      break

  return f
      

print("Enter input")
s = input()
lista=[]
lista=perms(s)
q=der(lista,s)
print("total derangements =",len(q))
for t in q:
  print(t)
  
