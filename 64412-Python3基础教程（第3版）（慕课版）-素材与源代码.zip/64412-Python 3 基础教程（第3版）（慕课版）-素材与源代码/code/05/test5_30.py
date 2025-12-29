# test5_30.py:异常处理结构的嵌套
x = [1, 2]
try:
    try:
        5/0
    except ZeroDivisionError:
        print('内部除0异常')
        x[2]/2
except IndexError:
    print('位置索引越界异常')
