a=input("Enter the String: ")
i=0
word=0
char=0
while i<len(a):
    if a[i]==' ':
        word+=1
    elif a[i]!=' ':
        char+=1
    i+=1
print(word)
print(char)
