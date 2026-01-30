a=eval(input("Enter the list: "))
i=0
lar=a[0]
while i<len(a):
    if a[i]>lar:
        lar=a[i]
    i+=1
print(lar)
    
