a=input("Enter the String: ")
i=0
res=""
while i<len(a):
    if a[i]=='A':
        res=res+'$'
    else:
        res=res+a[i]
    i+=1
print(res)
