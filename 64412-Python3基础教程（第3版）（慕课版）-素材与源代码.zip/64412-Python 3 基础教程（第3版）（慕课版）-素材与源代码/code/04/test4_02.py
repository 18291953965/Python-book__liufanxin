a = [
    ["韩愈", "hanyu"],
    ["柳宗元", "liuzongyuan"],
    ["苏洵", "suxun"],
    ["苏轼", "sushi"],
    ["苏辙", "suzhe"],
    ["欧阳修", "ouyangxiu"],
    ["王安石", "wanganshi"],
    ["曾巩", "zenggong"],
]


def getv(item):
    return item[1]  # 返回子列表项中的拼音用于排序


print("  排序前：", end="")
for c in a:
    print(c[0], end="\t")
a.sort(key=getv)
print("\n从前到后：", end="")
for c in a:
    print(c[0], end="\t")
a.sort(key=getv, reverse=True)
print("\n从后到前：", end="")
for c in a:
    print(c[0], end="\t")
