# test5_16.py：使用for……in循环
y = (1, 2, 3, (4, 5))
print(y, '包含的元素如下：')
for x in y:  # 用x迭代元组
    print(x)
y = 'book'
print('字符串"%s"包含的元素如下：' % y)
for x in y:  # 用x迭代字符串
    print(x)
y = [1, 2, 3]
print(y, '中每个元素乘以2，结果如下：')
for x in (1, 2, 3):
    print(x*2)
else:  # else部分在循环正常结束时执行
    print('else部分被执行')
