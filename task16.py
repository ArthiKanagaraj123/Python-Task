a=eval(input("Enter the list: "))
i=0
count=0
count1=0
while i<len(a):
    if type(a[i])==str:
        count+=1
        j=0
        b=a[i]
        while j<len(b):
            count1+=1
            j+=1
    i+=1
print(count)
print(count1)
        
