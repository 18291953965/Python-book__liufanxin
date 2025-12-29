# test7-06.py
file = open(r'd:\data1.txt', 'w')  # 打开文本文件
专业 = ['计算机应用技术', '工程造价', '会计学', '影视动画']  # 用列表表示一维数据
for n in range(len(专业)-1):  # 将最后一个数据之前的数据写入文件
    file.write(专业[n])  # 写入数据
    file.write(' ')  # 写入分隔符
file.write(专业[n+1])  # 写入最后一个数据
file = open(r'd:\data1.txt')  # 重新打开文件
print(file.read())  # 输出从文件读取的数据
file.seek(0)
zy = file.read()  # 将文件数据读出，存入字符串
print(zy)
data = zy.split(' ')  # 将字符串解析为列表，还原数据
print(data)