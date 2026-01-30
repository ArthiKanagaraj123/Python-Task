a=eval(input("Enter the list: "))
i=0
count=0
count1=0
while i<len(a):
    if a[i]%2==0:
        count+=1
    elif a[i]%2!=0:
        count1+=1
    i+=1
print("Even number of count: ",count)
print("Odd number of count: ",count1)
