# test5_14.py：为模式添加匹配条件
p = (2, 0)  # 预设二元组
match p:
    case (x, y) if x == y:
        print(p, '是直线y=x上的点')
    case (x, y):
        print(p, '不是直线y=x上的点')