id=["EQ001","EQ002","EQ003","EQ004","EQ001","EQ005","EQ003"]
b=len(id)
m=id.copy()
id=set(id)
print(id)

print(len(id))
if b>len(id):
    print("liste>set")
else:
    print("liste<set")
print(m)
j=[]
for i in range (len( m )):
    z=m.count(m[i])
    if z > 1 and m[i] not in j:
        j.append(m[i])
          
print (j)

