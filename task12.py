a=eval(input("Enter the List: "))
i=0
lar=a[0]
second_lar=a[0]
while i<len(a):
    if a[i]>lar:
        second_lar=lar
        lar=a[i]
    elif a[i]>second_lar and a[i]!=second_lar:
        second_lar=a[i]
    i+=1
print(second_lar)

    
