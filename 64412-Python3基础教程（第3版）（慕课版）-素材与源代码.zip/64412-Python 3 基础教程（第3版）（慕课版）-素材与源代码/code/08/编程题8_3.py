from random import *
a=ord('a')
b=ord('z')
cs={}
for n in range(1000):
    c=randint(a,b)
    if c in cs:
        cs[c]+=1
    else:
        cs[c]=1
for n in range(a,b+1):    
    if n in cs:
        print('%s:%s'%(chr(n),cs[n]),end='    ')
    else:
        print('%s:%s'%(chr(n),0),end='    ')
    if (n-96)%6==0:
        print()
