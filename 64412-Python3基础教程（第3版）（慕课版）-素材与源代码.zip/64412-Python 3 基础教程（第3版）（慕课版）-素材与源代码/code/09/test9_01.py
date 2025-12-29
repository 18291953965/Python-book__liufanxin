# test9_01.py:测试wordcloud库
import wordcloud
text = 'Larger canvases with make the code significantly slower. If you need a large word cloud, try a lower canvas size, and set the scale parameter.'
cloud = wordcloud.WordCloud().generate(text)  # 创建词云对象
cloud.to_file('test9_01.jpg')  # 将词云存入图片文件
