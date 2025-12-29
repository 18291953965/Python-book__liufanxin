c=input('请输入一个字符：')
print(c,'的Unicode码：',ord(c))
print('相邻字符：',chr(ord(c)-1),chr(ord(c)+1))
