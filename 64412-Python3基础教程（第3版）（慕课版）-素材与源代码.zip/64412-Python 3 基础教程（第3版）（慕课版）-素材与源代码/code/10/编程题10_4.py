class test:
    data=[]
    @staticmethod
    def sum():
        s=0
        for n in test.data:
            s+=n
        return s
test.data=[1,2,3,4,5]
print(test.data,'的和：',test.sum())
x=test()
print(x.data,'的和：',x.sum())
