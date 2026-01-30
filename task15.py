a=int(input("Enter the number: "))
i=2
c=0
while i<=a//2:
    if a%i==0:
        c+=1
    i+=1
if c==0:
    print("Prime number")
else:
    print("Not prime number")
