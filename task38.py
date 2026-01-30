a=input("Enter the 1st String: ")
b=input("Enter the 2nd String: ")
i=0
len1=0
len2=0
while i<len(a):
    len1+=1
    i+=1
j=0
while j<len(b):
    len2+=1
    j+=1
if len1>len2:
    print(a)
else:
    print(b)
