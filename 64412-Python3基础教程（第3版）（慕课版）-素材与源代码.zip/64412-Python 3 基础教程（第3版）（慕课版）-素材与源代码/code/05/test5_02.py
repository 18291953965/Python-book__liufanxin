# test5_02.py
a = eval(input("请输入第1个整数："))
b = int(input("请输入第2个整数："))
# 将a转换为浮点数输出
print("float(%s)=" % a, float(a))
print("格式化为浮点数：%e，%f" % (a, b))
# 创建复数输出
print("complex(%s,%s)=" % (a, b), complex(a, b))
