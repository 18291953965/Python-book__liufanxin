(*x,)=eval(input("请输入5个数："))
x.sort()
for a in x:
    print(a,end=' ')
print()
for a in x[::-1]:
    print(a,end=' ')
