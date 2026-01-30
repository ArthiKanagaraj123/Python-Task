a=input("Enter the String: ")
i=0
count=0
count1=0
while i<len(a):
    if a[i]=='a' or a[i]=='e' or a[i]=='i' or a[i]=='o' or a[i]=='u' or a[i]=='A' or a[i]=='E' or a[i]=='I' or a[i]=='O' or a[i]=='U':
        count+=1
    else:
        count1+=1
    i+=1
print("Count of vowels: ",count)
print("Count of consonents: ",count1)     
