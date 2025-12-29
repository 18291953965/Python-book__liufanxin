n=eval(input('请输入4位年份：'))
if (n %4==0 and n%100!=0) or n%400==0:
    print(n,'是瑞年')
else:
    print(n,'不是瑞年')
