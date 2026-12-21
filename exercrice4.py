a=[36.8,37.2,37.0,36.9]
b=[37.1,38.0,37.5,37.3]
c=a+b 
print(c)
s=0
for i in range(len(c)):
    s=s+c[i]
f=s/len(c)
print(f"la moyenne{f:.2f}")
d=max(c)
x=min(c)
print(d)
print(x)
f=[]
for i in range(len(c)):
    if c[i]>37.5:
        f.append(c[i])
print(f)
c.sort()
print(c)