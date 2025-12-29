# test10_01.py：用类处理诗词
class poem:
    def __init__(self, name, type, writer, content):  # 初始化对象属性
        self.name = name
        self.type = type
        self.writer = writer
        self.content = content

    def __str__(self):  # 将对象转换为字符串
        return '%s：%s\n作者：%s\n%s' % (self.type, self.name, self.writer, self.content)


p1 = poem('塞下曲', '唐诗', '卢纶', '月黑雁飞高，单于夜遁逃。\n欲将轻骑逐，大雪满弓刀。')
p2 = poem('如梦令·常记溪亭日暮', '宋词', '李清照',
          '常记溪亭日暮，沉醉不知归路。兴尽晚回舟，误入藕花深处。争渡，争渡，惊起一滩鸥鹭。')
p3 = poem('天净沙·春', '元曲', '白朴', '春山暖日和风，阑干楼阁帘栊，杨柳秋千院中。啼莺舞燕，小桥流水飞红。')
print(p1, '\n')  # 输出对象
print(p2, '\n')
print(p3)
