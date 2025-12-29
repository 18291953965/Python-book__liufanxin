# test6_05.py：用递归函数计算阶乘
def fac(n):  # 定义函数
    if n == 0:  # 递归调用的终止条件
        return 1
    else:
        return n*fac(n-1)  # 递归调用函数本身


print('5! =', fac(5))  # 调用函数
