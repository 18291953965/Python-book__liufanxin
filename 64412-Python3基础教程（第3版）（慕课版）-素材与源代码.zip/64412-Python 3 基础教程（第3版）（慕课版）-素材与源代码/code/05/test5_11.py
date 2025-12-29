# test5_11.py：根据成绩输出分级评语
x = int(input('请输入一个成绩（[0,100]内的整数）：'))
match x//10:  # 取除以10的整数
    case 9 | 10:
        print(x, '优秀')
    case 7 | 8:
        print(x, '中等')
    case 6:
        print(x, '及格')
    case _:
        print(x, '差或无效')
