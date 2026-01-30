a=input("Enter the String: ")
i=0
mul=1
while i<len(a):
    if a[i]>='0' and a[i]<='9':
        mul=mul*int(a[i])
    i+=1
print(mul)
        
