a=eval(input("Enter the list: "))
i=0
while i<len(a):
    if type(a[i])==int:
        if a[i]>45:
            print(a[i])
    i+=1
