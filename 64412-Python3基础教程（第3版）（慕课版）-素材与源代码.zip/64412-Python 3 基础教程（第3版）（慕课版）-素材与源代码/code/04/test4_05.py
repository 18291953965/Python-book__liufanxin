f=open('test4-05.txt',encoding='utf-8')#打开文件
r=f.__next__()#读取第1行
print(r.strip())#去掉行尾的换行符号后输出
r=f.__next__()#读取第2行
print(r.strip())
r=f.__next__()#读取第3行
print(r.strip())
r=f.__next__()#读取第4行
print(r.strip())
'''
for r in f:    #用循环迭代处理文件，每次读取一行
    print(r.strip())
'''