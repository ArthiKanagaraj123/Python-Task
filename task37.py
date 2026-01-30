a=input("Enter the String: ")
i=0
vowel=""
con=""
while i<len(a):
    if a[i]=='a' or a[i]=='e' or a[i]=='i' or a[i]=='o' or a[i]=='u' or a[i]=='A' or a[i]=='E' or a[i]=='I' or a[i]=='O' or a[i]=='U':
        vowel+=a[i]
    else:
        con+=a[i]
    i+=1
print(vowel)
print(con)
