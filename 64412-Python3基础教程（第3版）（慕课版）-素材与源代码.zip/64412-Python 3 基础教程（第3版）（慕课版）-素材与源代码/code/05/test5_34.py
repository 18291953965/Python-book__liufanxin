# test5_34.py：用try语句捕捉assert语句引发的异常
try:
    import math
    x = -5
    assert x >= 0, '参数x必须是非负数'
except Exception as ex:
    print('异常类型：', ex.__class__.__name__)
    print('异常信息：', ex)
