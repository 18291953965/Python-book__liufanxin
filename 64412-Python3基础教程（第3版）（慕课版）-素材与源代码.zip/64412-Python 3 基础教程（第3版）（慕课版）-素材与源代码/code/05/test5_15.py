'''
test5_15.py：从文件中检索唐诗
解题基本思路：
（1）文件中以书名号开头和结尾的行为唐诗标题，依次读取文件的每一行进行判断。
（2）如果是标题行，则判断是否为要检索的唐诗。如果是，则该行开始到下一个标题行或文件结束前的内容都属于要检索唐诗的内容。
（3）如果不是，继续读下一行，直到文件结束。
'''
f = open('test5_02.txt', encoding='utf-8')
c = input('请输入唐诗名称：')
ok = False
a = f.readline()
while a != '':  # a为空字符串时，文件已到末尾
    a = a.rstrip()  # 去掉末尾\n
    if (a.startswith('《') and a.endswith('》')):  # 测试是否为标题
        if ok:
            break  # 遇到下一个标题时，说明检索到的唐诗内容已结束，退出循环
        if a.find(c) > -1:  # 测试标题是否包含输入内容
            ok = True  # ok为True时，当前读取内容属于检索到的唐诗
    if ok:
        print(a)  # 是要检索的唐诗，输出其内容
    a = f.readline()  # 读下一行
if not ok:
    print('未找到名称包含 %s 的唐诗！' % c)
f.close()
