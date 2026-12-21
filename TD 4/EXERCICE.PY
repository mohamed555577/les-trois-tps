L=[36.8,37.1,37.5,38.2,37.9,37.4]
print(L)
print(L[0])
print(L[5])
print(L[2])
L.append(37.2)
print(L)
L[1]=37.0
print(L)
L.pop(3)
print(L)
print(len(L))
n=sum(L)/6
print(n)
print(max(L))
print(min(L))
m=[]
for i in range(len(L)):
    if L[i]>37.5 :
       m.append(L[i])
print(m)
