# test8_12.py：计算浮点运算时间
import time
s = 1e100
t1 = time.perf_counter_ns()
for n in range(10):
    s += 1e100
t2 = time.perf_counter_ns()
print('用for循环计算1e100累加10次的时间:%s纳秒' % (t2-t1))
s = 1e100
t1 = time.perf_counter_ns()
for n in range(10):
    s *= 1e100
t2 = time.perf_counter_ns()
print('用for循环计算1e100相乘10次的时间:%s纳秒' % (t2-t1))
