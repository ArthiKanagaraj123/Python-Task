a=eval(input("Enter the List: "))
i=0
res=[]
while i<len(a):
    b=a[i]
    temp=b[::-1]
    res+=[temp]
    i+=1
print(res)
    
    
