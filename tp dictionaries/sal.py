equipements={"ecg001":"fonctionnel","irm001":"en maintenance","scn001":"fonctionnel","ech001":"hors service"}
print( equipements)
print(equipements ["irm001"])
equipements["def001"]="fonctionnel"
equipements["ech001"]="en maintenance"
print (equipements)
del equipements ["scn001"]
print(equipements)
for key,value  in equipements.items():
    if value=="fonctionnel":
       print(key)
print(len(equipements))
s=0
for key,value  in equipements.items():
    if value=="fonctionnel":
       s= s+1
print(s)

