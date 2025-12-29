# test10_12.py,用类处理学生名单
import os
import pickle


class user:
    def __init__(self, name, age):  # 初始化对象
        self.name = name
        self.age = age

    def __str__(self):  # 定义对象如何转换为字符串
        return '(%s,%s)' % (self.name, self.age)


if os.path.exists('userdata.dat'):  # 如果文件存在，则读取其中的用户列表
    file = open('userdata.dat', 'rb')
    users = pickle.load(file)
    file.close()
else:
    users = []  # 文件不存在时，创建空的用户列表
while True:
    name = input('请输入姓名：')
    age = input('请输入年龄：')
    isexists = False
    for n in range(len(users)):  # 检查姓名是否已存在
        if users[n].name == name:
            isexists = True
            break
    if isexists:
        users[n].age = age  # 姓名存在时，修改年龄
    else:  # 姓名不存在时，创建对象并将其加入用户列表
        one = user(name, age)
        users.append(one)
    print('当前已有用户：')
    for a in users:  # 输出当前用户
        print(a, end='，')
    print()
    x = input('是否继续(y/n)?')
    if x.upper() == 'N':  # 退出时将用户列表存入文件
        file = open('userdata.dat', 'wb')
        pickle.dump(users, file)
        file.close()
        break
