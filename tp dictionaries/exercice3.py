constantes={"temperature":37.2,"frequence cardiaque":78,"frequence respiratoire":16,"saturation oxygene":98}
print(constantes)
print(constantes["temperature"])
constantes["frequence cardiaque"]=82
print(constantes)
constantes["frequence arterielle"]=41
print(constantes)
for key ,value in constantes.items():
    print(key,":",value)
s=0
for value in constantes.values():
    s=s+value
m=s/len(constantes)
print(f"la moyen est{m:.2f}")
l=[]
for key in constantes:
    l.append(key)
print(l)