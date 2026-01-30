a=input("Enter the String: ")
i=0
while i<len(a):
    if a[i]!='A' and a[i]!='Z':
        if a[i]!='a' and a[i]!='z':
            if a[i]!='0' and a[i]!='9':
                print(a[i])
    i+=1
