# test5_33.py：通过raise…from引发另一个异常
try:
    5/0  # 引发除0异常
except Exception as x:
    raise IndexError('位置索引超出范围') from x  # 引发另一个异常
