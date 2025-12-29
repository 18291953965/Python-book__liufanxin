# test5_09.py
x = 5
y = 10
print([x, y][x < y])  # x<y结果为True，输出y的值
print([x, y][x > y])  # x>y结果为False，输出x的值
