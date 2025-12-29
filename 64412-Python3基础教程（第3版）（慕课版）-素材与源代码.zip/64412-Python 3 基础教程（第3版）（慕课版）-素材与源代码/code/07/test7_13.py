# test7-13.py：登录密码验证
# 用文件存储用户的id和密码，每个用户的数据为一个字典对象
# 使用列表保存所有用户的数据。
import pickle
users = [{'id': 'admin', 'pwd': '135@$^'},
         {'id': 'guest', 'pwd': '123'},
         {'id': 'python', 'pwd': '123456'}]  # 创建用户列表
f = open('userdata.bin', 'wb')  # 打开保存用户数据的文件
pickle.dump(users, f)  # 将用户数据写入文件
f.close()  # 关闭文件
print('用户数据已经写入文件userdata.bin')
f = open('userdata.bin', 'rb')  # 重新打开文件
data = pickle.load(f)  # 读取文件中的数据
while True:
    id = input('请输入用户ID：')
    if id == '-1': # 输入-1可退出程序
        print('你已退出程序')
        break
    idok = False
    temp = ""
    for user in data:
        if id == user['id']:
            idok = True
            temp = user
            break
    if not idok:
        print('用户ID错误')
        continue
    pwd = input('请输入密码：')
    if id == '-1':# 输入-1可退出程序
        print('你已退出程序')
        break
    if temp['pwd'] != pwd:
        print('密码错误')
    else:
        print('恭喜你通过了身份验证')
