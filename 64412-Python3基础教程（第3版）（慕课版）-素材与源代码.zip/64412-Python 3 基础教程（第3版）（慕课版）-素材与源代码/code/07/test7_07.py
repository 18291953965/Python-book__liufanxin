# test7-07.py
import csv
s = [['姓名', '语文', '数学', '物理'], ['小明', 80, 85, 90],
     ['韩梅梅', 97, 87, 90], ['李雷', 88, 90, 70]]
file = open(r'd:\scores_data.txt', 'w+')  # 打开存储二维数据的文件
writer = csv.writer(file)  # 创建CSV文件写对象
for row in s:
    writer.writerow(row)  # 将二维数据中的一行写入文件
file.seek(0)
print(file.read())  # 输出从文件读取的数据
data = []  # 创建空列表，存储从文件读
file.seek(0)  # 将文件指针移动到文件开头
reader = csv.reader(file)
for row in reader:
    if len(row) > 0:
        data.append(row)  # 将非空行的数据加入列表
print(data)  # 查看还原的二维数据
for row in data:
    print('%8s\t%s\t%s\t%s' % (row[0], row[1], row[2], row[3]))  # 数据格式化输出
