# test5_10.py：判断rgb颜色
x = input('请输入一个表示颜色的字符：')
match x:
    case 'r':
        print(x, '表示红色')
    case 'g':
        print(x, '表示绿色')
    case 'b':
        print(x, '表示蓝色')
    case _:
        print(x, '是无效字符')
