a=eval(input('请输入第一个数：'))
b=eval(input('请输入第二个数：'))
c=eval(input('请输入第三个数：'))
if a>b:
    a,b=b,a    #交换a,b的值
if a>c:
    a,c=c,a    #交换a,c的值
if b>c:
    b,c=c,b    #交换a,b的值
print(a,b,c)

