#输入两个整数，用不同的转换方法
a=eval(input('请输入第1个整数：'))
b=int(input('请输入第2个整数：'))
#将a转换为浮点数输出
print('float(%s)=' % a,float(a))
print('格式化为浮点数：%e，%f' % (a,b))
print('complex(%s,%s)=' % (a,b),complex(a,b))			#创建复数输出
from fractions import Fraction  			        #导入分数构造函数
print('Fraction(%s,%s)=' % (a,b),Fraction(a,b)) 		#创建分数输出

#执行各种数字运算
print('幂运算：%s**%s=' % (a,b),a**b)
print('按位取反：~%s=%s  ~%s=%s' % (a,~a,b,~b))
print('加法运算：%s+%s=' % (a,b),a+b)
print('减法运算：%s-%s=' % (a,b),a-b)
print('乘法运算：%s*%s=' % (a,b),a*b)
print('/除法运算：%s/%s=' % (a,b),a/b)
print('/除法运算：%s/%s=' % (float(a),b),float(a)/b)
print('//除法运算：%s//%s=' % (a,b),a//b)
print('//除法运算：%s//%s=' % (float(a),b),float(a)//b)

#将a转换为二进制、八进制和十六进制
print('转换为二进制：bin(%s)=' % a,bin(a))
print('转换为八进制：oct(%s)=' % a,oct(a))
print('转换为十六进制：hex(%s)=' % a,hex(a))
#构造字符串
print('str(%s)*%s='%(a,b),str(a)*b)
