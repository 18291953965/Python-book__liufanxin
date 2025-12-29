# test5_12.py：判断二元组表示的点的位置
p = eval('(' + input('请输入点坐标（逗号分隔）：') + ')')  # 将输入转换为元组
match p:
    case (0, 0):
        print(p, '为坐标原点')
    case (0, y):  # 匹配第1个值为0的任意二元组
        print(p, '为Y轴上的点')
    case (x, 0):  # 匹配第2个值为0的任意二元组
        print(p, '为X轴上的点')
    case (x, y):  # 匹配的任意二元组
        print(p, '不是坐标轴上的点')
    case _:  # 匹配非二元组
        print(p, '不是二元组')
