# test7-12.py
# 随机生成10个100以内的整数,在其中查找输入的数据，输出其位置
import random
data = []
for i in range(10):  # 使用随机函数生成数据
    data.append(random.randrange(100))
data.sort()  # 排序
print('数据：', end='')
for a in data:  # 输出数据
    print(a, end=' ')
print()
x = eval(input('请输入一个要查找的数据：'))
start = 0
end = len(data)-1
mid = (start+end)//2
while start <= end:
    if data[mid] == x:
        print('%s是第%s个数据' % (x, mid+1))
        break
    else:
        if x < data[mid]:
            end = mid-1
        else:
            start = mid+1
    mid = (start+end)//2
if start > end:
    print('不包含%s' % x)
