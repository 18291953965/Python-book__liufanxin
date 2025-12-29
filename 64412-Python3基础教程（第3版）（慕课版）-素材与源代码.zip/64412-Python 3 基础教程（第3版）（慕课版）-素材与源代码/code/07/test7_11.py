# test7-11.py
# 随机生成10个100以内的整数，在其中查找输入的数据，输出其位置
import random
data = []
for i in range(10):  # 使用随机函数生成数据
    data.append(random.randrange(100))
print('数据：', end='')
for a in data:  # 输出数据
    print(a, end=' ')
print()
x = eval(input('请输入一个要查找的数据：'))
k = False
for i in range(len(data)):  # 按顺序查找
    if x == data[i]:
        print('%s是第%s个数据' % (x, i+1))
        k = True
        break
if k == False:
    print('不包含%s' % x)
