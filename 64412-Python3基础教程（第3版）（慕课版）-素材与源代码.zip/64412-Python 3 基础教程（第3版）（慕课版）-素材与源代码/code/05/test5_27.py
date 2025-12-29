# test5_27.py:捕捉多个异常
x = [1, 2]
try:
    x[0]/0
except ZeroDivisionError:
    print('除0异常')
except IndexError:
    print('位置索引超出范围')
else:
    print('没有异常')
