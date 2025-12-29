# test7_09.py
# 随机生成10个100以内的两位整数，使用冒泡排序将这些数据按从小到大的顺序排序
import random

data = []
n = 10  # 设置要排序的数据个数
for i in range(n):  # 使用随机函数生成待排序的数据
    data.append(random.randint(10, 99))
print("排序前：", end="")
for a in data:  # 输出排序前的数据
    print(a, end="  ")
print()
for i in range(n - 1):  # n个数，需要处理n-1轮，i取0,1,2,…,n-2
    for j in range(n - i - 1):
        if data[j] > data[j + 1]:  # 比较相邻的两个数，满足条件则交换位置
            t = data[j]
            data[j] = data[j + 1]
            data[j + 1] = t
print("排序后：", end="")
for a in data:  # 输出排序后的数据
    print(a, end="  ")

"""
# test7-09.py
# 随机生成10个100以内的两位整数，使用冒泡法按从小到大的顺序排序
import random

data = [random.randint(10, 99) for n in range(10)]  # 随机生成10个100以内的两位整数
n = 10  # 设置要排序的数据个数
print("排序前：", str(data)[1:-1])  # 输出排序前的数据
# 执行排序操作
for i in range(n - 1):  # n个数据，需要选择n-1轮，i取0、1、2……n-2
    for j in range(n - i - 1):
        if data[j] > data[j + 1]:  # 比较相邻的两个数，满足条件则交换位置
            t = data[j]
            data[j] = data[j + 1]
            data[j + 1] = t
print("排序后：", str(data)[1:-1])  # 输出排序后的数据
"""
