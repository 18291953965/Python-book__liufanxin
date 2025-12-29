# test6_14_3.py：调用test6_14_1.py中定义的函数检索唐诗
from test6_14_1 import getPoem
key = '渭城曲'
s = getPoem(key)
if s == '':
    print('未找到名称包含“%s”的唐诗！' % key)
else:
    print(s)
