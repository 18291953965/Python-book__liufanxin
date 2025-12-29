# test7-04.py：读取CSV文件数据
f = open('test7-04.csv')
for a in f:
    b = a.strip().split(',')  # 分解每行中的数据
    for c in b:  # 输出每行中的数据项
        print(c, end='\t')
    print()
f.close()
