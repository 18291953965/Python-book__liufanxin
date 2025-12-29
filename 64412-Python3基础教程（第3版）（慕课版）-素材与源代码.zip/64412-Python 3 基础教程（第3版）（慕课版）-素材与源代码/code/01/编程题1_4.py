def fac(n):
    if n==0:
        return 1
    else:
        return n*fac(n-1)
a=eval(input('请输入一个整数：'))
print(a,'!=',fac(a))
