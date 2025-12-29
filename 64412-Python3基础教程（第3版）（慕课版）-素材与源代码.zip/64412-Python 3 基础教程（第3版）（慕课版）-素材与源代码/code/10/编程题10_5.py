class matrix:
    def __init__(self,m,n):
        #初始化矩阵
        self.data=[]
        self.row=m
        self.col=n
        for a in range(m):
            self.data.append([])
            for b in range(n):
                self.data[a].append(0)#矩阵元素初始化为0
    
    def setData(self,d):#将数据存入矩阵
        for a in range(self.row):
            for b in range(self.col):
               self.data[a][b]=d[a][b] 
    def showData(self):#输出矩阵
        m=-9999999
        for a in range(self.row):  #找出最大值
            for b in range(self.col):
                if m < self.data[a][b]:
                    m=self.data[a][b]
        ml=len(str(m))#获得最大位数
        ml+=1        
        for a in range(self.row):            
            for b in range(self.col):
                print('{0:{1}}'.format(self.data[a][b],ml),end='')
            print()
                
    def tran(self):#转置矩阵
        data=[]
        n=self.row
        m=self.col
        for a in range(m):
            data.append([])
            for b in range(n):
                data[a].append(0)
                data[a][b]=self.data[b][a]        
        self.data=data
        self.row=m
        self.col=n
    def add(self,mb):#矩阵加法
        for a in range(self.row):
            for b in range(self.col):
                self.data[a][b]+=mb.data[a][b]
x=matrix(3,2)
x.setData([[1,2],[3,4],[5,6]])
print('输出矩阵x：')
x.showData()
x.tran()
print('x的转置矩阵：')
x.showData()
x.tran()#再转置，还原
y=matrix(3,2)
y.setData(((10,20),(30,40),(50,60)))
print('输出矩阵y：')
y.showData()
x.add(y)
print('输出矩阵x+y：')
x.showData()
