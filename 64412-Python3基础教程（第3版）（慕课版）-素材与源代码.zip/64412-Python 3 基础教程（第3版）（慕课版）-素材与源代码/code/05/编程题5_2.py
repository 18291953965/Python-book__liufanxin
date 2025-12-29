x = eval(input("请输入一个整数："))
y = x
t = True
while t:
    x += 1
    n = 2
    while n < x - 1:
        if x % n == 0:
            break  # 若余数为0，说明x不是素数，结束当前循环
        n += 1
    else:
        print("大于%s的最小素数是：" % y, x)  # 正常结束循环，说明x没有被[2,x-1]范围内的数整除，是素数，输出
        t = False
