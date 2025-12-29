import jieba				#导入jieba库

str='神舟飞船是中国自行研制、具有完全自主知识产权的空间载人飞船'
jieba.add_word('神舟飞船')
jieba.add_word('知识产权')
result=jieba.lcut(str)
print(','.join(result))
