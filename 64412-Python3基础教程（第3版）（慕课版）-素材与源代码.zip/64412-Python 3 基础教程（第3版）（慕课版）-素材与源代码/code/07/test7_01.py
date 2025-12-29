# test7-01.py：从文件中提取唐诗目录
f = open('test7-01.txt', encoding='utf-8')
index = 1
line = 1
for a in f:
    if a.startswith('《'):
        print('%s、%-8s\t第%s行' % (index, a[1:-2], line))
        index += 1
    line += 1
f.close()
