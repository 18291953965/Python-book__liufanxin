import jieba.posseg as pseg
import wordcloud
import tkinter
from PIL import Image,ImageTk
file=open('追风筝的人.txt',encoding='utf-8')       		#指定编码确保正确分词
str=file.read()
file.close()
wlist=pseg.lcut(str)                           			#分词，获得词语列表
wtimes={}           
cstr=[];sw=[]
for a in wlist:                                 		#统计词语出现的次数
    if a.flag== 'nr' :
        wtimes[a.word]=wtimes.get(a.word,0)+1                   #将词语加入字典并计数
        cstr.append(a.word)
    else: sw.append(a.word)

text=' '.join(cstr)
cloud=wordcloud.WordCloud(font_path='simsun.ttc',background_color='white'
                           ,stopwords=sw,collocations=False,
                           width=800,height=600).generate(text) #生成词云
file=cloud.to_file('编程题9_4.png')  				#将词云写入图像
root=tkinter.Tk()                   				#创建Tk窗口
img=Image.open('编程题9_4.png')      				#打开词云图像
pic=ImageTk.PhotoImage(img)
imgLabel=tkinter.Label(root,image=pic)				#将词云作为标签图像
imgLabel.pack()                         			#打包标签
root.mainloop()
