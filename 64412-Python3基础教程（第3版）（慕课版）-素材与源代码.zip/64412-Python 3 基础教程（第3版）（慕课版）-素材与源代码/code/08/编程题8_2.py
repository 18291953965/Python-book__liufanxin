from turtle import *
c=['Blue','Red','Gold','Green','Purple']
r=100
x=0
y=0
for n in range(5):
    fillcolor(c[n])
    begin_fill()
    up()
    goto(x,y)
    pd()
    circle(r)
    r-=20
    y+=20
    end_fill()
ht()
done()
