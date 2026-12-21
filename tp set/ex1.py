a={"P001","P002","P003","P004","P005"}
b={"P003","P004","P006","P007"}
print(a)
print(b)
q= a.intersection(b)
print("les patients suive par les deux services",q)
f=a.difference(b)
print("les patients suivé par le service a est",f)
m=b.difference(a)
print("les patients suivé par le service b est",m)
j=a.union(b)
print("tout les patients suive par au moin un servise",j)
print(len(j))