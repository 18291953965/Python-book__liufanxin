# test5_35.py：输出数字金字塔
for x in range(1, 10):
    print(' '*(15-x), end='')  # 输出每行前的空格，以便对齐
    n = x
    while n >= 1:  # 输出每行前半部分数据
        print(n, sep='', end='')
        n -= 1
    n += 2
    while n <= x:  # 输出每行的剩余数据
        print(n, sep='', end='')
        n += 1
    print()  # 换行
