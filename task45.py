a=eval(input("Enter the list: "))
i=0
while i<len(a):
    if type(a[i])==int and a[i]%2!=0:
        print(a[i]*a[i])
    i+=1
    
        
