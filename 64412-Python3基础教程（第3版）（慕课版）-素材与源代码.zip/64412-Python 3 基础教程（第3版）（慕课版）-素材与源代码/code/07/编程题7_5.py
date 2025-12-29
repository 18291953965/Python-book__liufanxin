a=(1,2,3,4)
b=['Python','Java','Abc']				
c={'姓名':'John','年龄':25}				
f=open('c7objdata.bin','wb')	
import pickle						
pickle.dump(a,f)					
pickle.dump(b,f)
pickle.dump(c,f)
f.close()						
f=open('c7objdata.bin','rb') 
			
a=pickle.load(f)
print(a)
b=pickle.load(f)
print(b)
c=pickle.load(f)
print(c)
f.close()
