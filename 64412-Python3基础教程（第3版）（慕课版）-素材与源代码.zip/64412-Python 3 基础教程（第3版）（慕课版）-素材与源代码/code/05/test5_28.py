# test5_28.py:
x = [1, 2]
try:
    x[0]/0  # 此处引发除0异常
except (ZeroDivisionError, IndexError) as exp:  # 处理多种异常
    print('出错了：')
    print('异常类型：', exp.__class__.__name__)  # 输出异常类名称
    print('异常信息：', exp)  # 输出异常信息
