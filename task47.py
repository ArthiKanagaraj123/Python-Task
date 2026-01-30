a=input("Enter the String: ")
i=0
res=""
while i<len(a):
    if a[i]==" ":
        res+='-'
    else:
        res+=a[i]
    i+=1
print(res)
