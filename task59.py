a=input("Enter the String: ")
i=0
res=""
while i<len(a):
    if i%2==0:
        res+=a[i]
    i+=1
print(res)
