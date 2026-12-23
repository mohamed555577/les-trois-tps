a=input("saisir la chaine")
for i in a:
   for j in a[i::]:
     if i==j:
        a.pop(j)
print(a)