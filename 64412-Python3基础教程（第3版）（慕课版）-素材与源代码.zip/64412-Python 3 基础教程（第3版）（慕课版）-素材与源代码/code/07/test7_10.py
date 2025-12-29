# test7-10.py
# 随机生成10个100以内的两位整数，使用插入法按从小到大的顺序排序
import random
data = []
n = 10  # 设置要处理的数据个数
for i in range(n):  # 使用随机函数生成待排序的数据
    data.append(random.randint(10, 99))
print('排序前：', end='  ')
for a in data:  # 输出排序前的数据
    print(a, end='  ')
print()
data2 = [data[0]]  # 将第1个数放入新列表
for i in range(1, n):  # 依次插入剩余的n-1个数，需要选择n-1轮
    k = i  # 设置默认插入位置为i
    for j in range(len(data2)):  # 在新列表data2中查找插入位置
        if data[i] < data2[j]:
            k = j  # 记录找到的插入位置
            break
    data2.insert(k, data[i])  # 插入第i个数据
print('排序后：', end='  ')
for a in data2:  # 输出排序后的数据
    print(a, end='  ')
