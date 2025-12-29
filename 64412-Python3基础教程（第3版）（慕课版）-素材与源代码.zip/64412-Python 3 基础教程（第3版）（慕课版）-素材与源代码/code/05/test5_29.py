# test5_29.py:使用traceback模块获得堆栈跟踪信息
x = [1, 2, 3]
try:
    print(x[3])
except:
    import sys
    x = sys.exc_info()
    print('异常类型：%s' % x[0].__name__)
    print('异常描述：%s' % x[1])
    print('堆栈跟踪信息:')
    import traceback
    traceback.print_tb(x[2])
