a=eval(input("Enter the list: "))
i=0
sum=0
while i<len(a):
    if type(a[i])==int:
        sum+=a[i]
    i+=1
if sum>=65 and sum<=90:
    print(chr(sum))
else:
    print("Ignore")
