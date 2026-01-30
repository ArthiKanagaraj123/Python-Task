a=eval(input("Enter the list: "))
i=0
while i<len(a):
    if type(a[i])==str :
        word=a[i]
        if a[i]==word[::-1]:
            print(a[i])
    i+=1
    
        
