a=eval(input("Enter the list: "))
i=0
odd=[]
even=[]
while i<len(a):
    if a[i]>0:
        odd+=[a[i]]
    else:
        even+=[a[i]]
    i+=1
print(odd)
print(even)
