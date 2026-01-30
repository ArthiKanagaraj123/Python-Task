a=eval(input("Enter the list: "))
i=0
product=1
while i<len(a):
    product*=a[i]
    i+=1
print(product)
