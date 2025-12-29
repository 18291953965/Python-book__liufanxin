# test5_20.py：输出100以内的素数
print(1, 2, 3, end=" ")     # 1、2、3是素数，直接输出，end=" "使后续输出不换行
for x in range(4, 100):
    for n in range(2, x):
        if x % n == 0:      # 若余数为0，说明x不是素数，结束当前for循环
            break
    else:
        print(x, end=' ')   # 正常结束for循环，说明x是素数，输出
else:
    print('over')
