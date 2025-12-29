a=eval(input('请输入第1个数：'))
b=eval(input('请输入第2个数：'))
c=eval(input('请输入第3个数：'))
d=eval(input('请输入第4个数：'))
x=[]							#创建列表
x.append(a)     				#将数据加入列表
x.append(b)
x.append(c)
x.append(d)
print('列表：',x)
y=tuple(x)					    #创建元组
print('元组：',y)
x.sort()						#列表排序
print('从小到大：',end=' ')
for v in x: 					#遍历列表
    print(v,end=' ')
x.reverse()					   #反转顺序
print('\n从大到小：',end=' ')
for v in x:
    print(v,end=' ')