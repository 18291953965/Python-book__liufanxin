a = input("请输入多个数(用英文逗号分隔)：")
b = eval("{" + a + "}")  # 将输入数据转换为集合
print("无重复的数据：", end="")
for c in b:
    print(c, end=" ")
