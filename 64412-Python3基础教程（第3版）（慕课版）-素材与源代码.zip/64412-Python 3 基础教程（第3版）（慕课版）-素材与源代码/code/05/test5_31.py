# test5_31.py:使用finally语句
try:
    print(5/0)  # 发生除0异常
except:
    print('出错了！')  # 发生异常后执行该语句
finally:
    print('finally部分已执行！')  # 无论是否发生异常，都会执行该语句
print('over')  # 异常处理结构的后续代码
