a=eval(input("Enter the List: "))
i=0
res=[]
while i<len(a):
    j=i+1
    count=0
    while j<len(a):
        if a[i]==a[j]:
            count+=1
        j+=1
    if count==0:
        res+=[a[i]]
    i+=1
print(res)
            
