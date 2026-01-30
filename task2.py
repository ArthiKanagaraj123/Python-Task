a=eval(input("Enter the list: "))
i=0
s=a[i]
while i<len(a):
    if a[i]<s:
        s=a[i]
    i+=1
print(s)


    
    
