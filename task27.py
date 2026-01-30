a=eval(input("Enter the list: "))
i=0
sum=0
mul=1
while i<len(a):
    if type(a[i])==int:
        if a[i]%2==0:
            sum+=a[i]
        else:
            mul*=a[i]
    i+=1
print("sum of even numbers: ",sum)
print("product of odd numbers: ",mul)
