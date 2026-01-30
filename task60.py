a=eval(input("Enter the list: "))
i=0
b=[]
while i<len(a):
    if a[i]%2!=0:
        b+=[a[i]]
    i+=1
print(b)
    
