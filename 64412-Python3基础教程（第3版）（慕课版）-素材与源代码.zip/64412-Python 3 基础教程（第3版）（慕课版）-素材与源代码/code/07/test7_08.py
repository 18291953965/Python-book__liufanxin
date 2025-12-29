# test7-08.py
# 随机生成10个100以内的两位整数，使用选择法按从小到大的顺序排序
import random
data = []
n = 10  # 设置要处理的数据个数
for i in range(n):  # 使用随机函数生成待排序的数据
    data.append(random.randint(10, 99))
print('排序前：', end='')
for a in data:  # 输出排序前的数据
    print(a, end='  ')
print()
for i in range(n-1):  # n个数据，需要选择n-1轮
    k = i  # 第i轮开始时，假设第i个数最小
    for j in range(i+1, n):  # 依次将剩下的数与已找到的最小数比较，找到更小的数
        if data[j] < data[k]:
            k = j  # 记录找到的更小数的位置
    # 第i轮比较完，找到的当前最小数的位置在k中，执行交换
    if i != k:
        t = data[i]
        data[i] = data[k]
        data[k] = t
print('排序后：', end='')
for a in data:  # 输出排序后的数据
    print(a, end='  ')
