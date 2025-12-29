# test6_14_1.py：定义函数，从文件中检索唐诗
def getPoem(key, filename='test6_14_2.txt'):
    f = open(filename, encoding='utf-8')
    ok = False
    a = f.readline()
    rs = ''
    while a != '':  # a为空字符串时，文件已到末尾
        a = a.rstrip()  # 去掉末尾\n
        if (a.startswith('《') and a.endswith('》')):  # 测试是否为标题
            if ok:
                break  # 遇到下一个标题时，说明检索到的唐诗内容已结束，退出循环
            if a.find(key) > -1:  # 测试标题是否包含输入内容
                ok = True  # ok为True时，当前读取内容属于检索到的唐诗
        if ok:
            rs += a+'\n'  # 记录要检索唐诗包含的行
        a = f.readline()  # 读下一行
    if not ok:
        rs = ''
    return rs


if __name__ == '__main__':
    # 模块独立运行时，执行下面的代码
    key = '春晓'
    s = getPoem(key)
    if s == '':
        print('未找到名称包含“%s”的唐诗！' % key)
    else:
        print(s)
