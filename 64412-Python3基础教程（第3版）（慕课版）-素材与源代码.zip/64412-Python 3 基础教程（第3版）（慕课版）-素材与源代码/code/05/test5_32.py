# test5_32.py：传递异常
try:
    raise IndexError  # 引发IndexError异常
except:
    print('出错了')
    raise  # 再次引发IndexError异常
