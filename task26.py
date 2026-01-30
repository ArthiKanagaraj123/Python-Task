a=eval(input("Enter the list: "))
odd=[]
even=[]
i=0
while i<len(a):
    if a[i]%2==0:
        even=even+[a[i]]
    else:
        odd=odd+[a[i]]
    i+=1
print(odd)
print(even)
