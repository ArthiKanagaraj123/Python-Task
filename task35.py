a=eval(input("Enter the list: "))
b=[]
i=len(a)-1
j=0
while i>=0:
    b[j]+=a[i]
    j+=1
    i-=1
print(b)
