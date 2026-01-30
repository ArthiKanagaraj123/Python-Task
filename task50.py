a=input("Enter the String: ")
i=0
sum=0
while i<len(a):
    if not(a[i]>='A' and a[i]<='Z' or
           a[i]>='a' and a[i]<='z' or
           a[i]>='0' and a[i]<='9'):
        sum+=ord(a[i])
    i+=1
print(sum)
        
