a=input("Enter the String: ")
i=0
res=""
while i<len(a):
    if a[i]>='A' and a[i]<='Z':
        res=res+chr(ord(a[i])+32)
    else:
        res=res+a[i]
    i+=1
print(res)
