# test6_25.py
def yanghui(n):
    if not str(n).isdecimal() or n < 2 or n > 25:
        # 限制杨辉三角阶数，避免数字太大
        print('杨辉三角函数yanghui(n)，参数n必须是不小于2且不大于25的正整数')
        return False
    # 使用列表对象生成杨辉三角
    x = []
    for i in range(1, n+1):  # 生成初始值均为1的杨辉三角矩阵
        x.append([1]*i)
    # 计算杨辉三角矩阵中不是第一列和主对角线上的元素的值
    for i in range(2, n):
        for j in range(1, i):
            x[i][j] = x[i-1][j-1]+x[i-1][j]
    # 输出杨辉三角
    for i in range(n):
        if n <= 10:
            print(' '*(40-4*i), end='')  # 超过10阶时按左对齐输出
        for j in range(i+1):
            print('%-8d' % x[i][j], end='')
        print()


###独立运行测试代码开始####################################################
if __name__ == '__main__':
    print('程序独立自运行,10阶杨辉三角如下：')
    yanghui(10)
