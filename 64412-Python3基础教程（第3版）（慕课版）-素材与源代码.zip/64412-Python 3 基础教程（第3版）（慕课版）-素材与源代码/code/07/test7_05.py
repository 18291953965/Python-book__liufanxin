# test7_05.py：超级计算机排序
f = open("test7_05.csv")
d = []
a = f.readline()  # 读取标题行
t = a.strip().split(",")  # 分解数据项
for a in f:  # 读取CSV文件中的数据，存入列表d
    b = a.strip().split(",")
    d.append(b)


def getv(a):
    return float(a[4])  # 返回峰值运算速度用于排序


d.sort(key=getv, reverse=True)  # 按峰值运算速度从高到低排序
print(t[0], "%-9s%-7s%-9s" % (t[1], t[2], t[3]), t[4])  # 输出标题行
for n, a in enumerate(d, 1):  # n迭代序号，a迭代d中的子列表
    cn = a[1]
    if ord(cn[0]) < 123:
        cn = cn.ljust(14)  # 英文填充半角空格
    else:
        cn = cn.ljust(7, chr(12288))  # 中文填充全角空格
    a2 = a[2].ljust(6, chr(12288))
    s = "{0:^5d}{1}{2}{3:<18}{4}".format(n, cn, a2, a[3], a[4])  # 格式化，以便对齐输出
    print(s)
f.close()
