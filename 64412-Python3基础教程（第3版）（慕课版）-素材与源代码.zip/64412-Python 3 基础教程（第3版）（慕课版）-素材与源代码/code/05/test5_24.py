# test5_24.py：用for循环输出100～999范围内的前10个回文数字
a = []
n = 0
for x in range(100, 999):
    s = str(x)
    if s[0] != s[-1]:
        continue    # 如果x不是回文数字，回到循环开头，x取下一个值开始循环
    a.append(x)     # x是回文数字，将其加入列表
    n += 1          # 累计获得的回文数字个数
    if n == 10:
        break       # 找出10个回文数字时，跳出for循环
print(a)            # break跳出时，跳转到该处执行