a=input("Enter the String; ")
b=""
i=len(a)-1
while i>=0:
    b+=a[i]
    i-=1
if(a==b):
    print("Palindrome")
else:
    print("Not")
