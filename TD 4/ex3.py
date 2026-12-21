equip=["ECG","IRM","Scanner","Echographe","moniteur multiparamétrique"]
print(equip)
equip.append("défibrillateur")
print(equip)
equip.pop(2)
print(equip)
cte=0
for i in range(len(equip)):
    if equip[i]=="ECG":
        cte=1
        break
    else:
        cte=2
if cte==1:
    print("ECG exicte")
else:
    print("ECG n'exicte pas")
k=[]
for i in range(len(equip)):
     if len(equip[i])>8:
        k.append(equip[i])
print(k)
print(len(equip))
ahmed=equip.copy()
print(ahmed)
print(equip)