# test6_10.py：在函数内部声明全局变量
def show():
    global a  # 声明a是全局变量
    print("函数内部赋值前：a =", a)  # 输出全局变量a
    a = 100  # 为全局变量a赋值
    print("函数内部赋值后：a =", a)


a = 10
show()
print(a)
