a=eval(input("Enter the list: "))
i=0
mul=1
while i<len(a):
    if a[i]>0:
        mul*=a[i]
    i+=1
print(mul)
