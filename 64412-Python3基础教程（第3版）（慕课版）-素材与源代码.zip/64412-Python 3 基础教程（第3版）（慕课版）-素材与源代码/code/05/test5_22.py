# test5_22.py：输出100以内的素数
x = 1
while x < 100:
    n = 2
    while n < x-1:
        if x % n == 0:
            break  # 若余数为0，说明x不是素数，结束当前循环
        n += 1
    else:
        print(x, end=' ')  # 正常结束循环，说明x没有被[2,x-1]范围内的数整除，是素数，输出
    x += 1
else:
    print('over')
