a=input("Enter the string: ")
i=0
count=0
count1=0
count2=0
while i<len(a):
    if a[i]>='A' and a[i]<='Z' or a[i]>='a' and a[i]<='z':
        count+=1
    elif a[i]>='0' and a[i]<='9':
        count1+=1
    else:
        count2+=1
    i+=1
print(count)
print(count1)
print(count2)
