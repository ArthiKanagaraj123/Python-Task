a=eval(input("Enter the list: "))
i=0
while i<len(a):
    if a[i]>='A' and a[i]<='Z':
        print(chr(ord(a[i])+32))
    elif a[i]>='a' and a[i]<='z':
        print(chr(ord(a[i])-32))
    elif a[i]>='0 'and a[i]<='9':
        print("0")
    else:
        print("*")
    i+=1
