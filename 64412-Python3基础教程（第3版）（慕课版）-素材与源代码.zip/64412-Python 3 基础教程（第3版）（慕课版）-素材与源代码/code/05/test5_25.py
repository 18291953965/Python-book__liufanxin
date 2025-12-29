# test5_25.py
a = []
n = 0
x = 100
while x < 999:
    s = str(x)
    if s[0] != s[-1]:
        x = x+1
        continue    # x如果不是回文数字，回到循环开头，x取下一个值开始循环
    a.append(x)     # x是回文数字，将其加入列表
    n += 1          # 累计获得的回文数字个数
    x = x+1
    if n == 10:
        break       # 找出10个回文数字时，跳出while循环
print(a)            # break跳出时，跳转到该处执行
