import jieba.posseg as pseg

file = open("追风筝的人.txt", encoding="utf-8")  # 指定编码确保正确分词
str = file.read()
file.close()
wlist = pseg.lcut(str)  # 分词，获得词语列表
wtimes = {}
cstr = []
sw = []
for a in wlist:  # 统计词语出现的次数
    if a.flag == "nr":
        wtimes[a.word] = wtimes.get(a.word, 0) + 1  # 将词语加入字典并计数
        cstr.append(a.word)
    else:
        sw.append(a.word)
wlist = list(wtimes.keys())
wlist.sort(key=lambda x: wtimes[x], reverse=True)  # 按数量从大到小排序
for a in wlist[:10]:  # 输出出场数最多的前10名
    print(a, wtimes[a], sep="\t")
