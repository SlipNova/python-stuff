data = {
    'age': [35,41,23,32,28,36,45,39,44,29],
    'income': ['70000','90000','50000','60000','','75000','100000','80000','95000','55000'],
    'date':['2020-01-01','2020-01-02','2020-01-03','2020-01-04','2020-01-05','2020-01-06','2020-01-07','','2020-01-09','2020-01-10'],
    'marital_status':['married','single','married','single','married','single','married','single','married','single'],
    'gender':['female','male','male','female','female','male','female','male','male','female']
}
count=1
d=0
e=0
for x in data:
     if(e!=2):
         print(x,end="         ")
     else:
         print(x,end="            ")
     e=e+1
     count=count+1

print()
for i in range(10):
      for z in data.values():
          if(d%5==0 and d!=0):
              print()
    
           
          if (z[i]==''):
                 print("null", end="            ");
                 d=d+1
                 
          else:
                 print(z[i],end="          ")
                 d=d+1
                 


