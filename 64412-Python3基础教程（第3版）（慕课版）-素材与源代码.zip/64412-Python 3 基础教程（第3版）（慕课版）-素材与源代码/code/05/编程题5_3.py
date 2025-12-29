n = ord("A")
for i in range(9):
    print(" " * (20 - i), end="")  # 输出每行前面的空格，以便对齐字符
    for x in range(-i, i + 1):  # 输出每行字符
        print(chr(n + abs(x)), end="")
    print()
