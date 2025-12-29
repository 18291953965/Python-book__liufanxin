d=[[]]
for n in range(1,6):
    d[0].append(n)
for n in range(1,5):
    d.append([])
    for k in range(1,5):
        d[n].append(d[n-1][k])
    d[n].append(d[n-1][0])
print('矩阵：')
for i in range(5):
    for j in range(5):
        print(d[i][j],end=' ')
    print()

f=open('矩阵.csv','w')
for i in range(5):
    for j in range(5):
        print(d[i][j],end=' ',file=f)
    print(file=f)
f.close()
