from random import *
a=[]
while len(a)<10:
    n=randint(2,1000)
    s=True
    for i in range(2,int(n/2)+1):
        if n%i==0:
            s=False
            break
    if s:
        if not n in a:
            a.append(n)
a.sort()
for n in a:
    print(n,end=" ")
