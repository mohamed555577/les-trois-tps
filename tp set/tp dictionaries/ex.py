patient={"id":"p001","nom":"ahmed","age":25,"taille":1.75,"poids":70.5,"group sanguin":"o+"}
print(patient)
print(patient["nom"])
print(patient["age"])
print(patient["group sanguin"])

patient["poids"]=72.0
print(patient)
patient["sexe"]="M"
print(patient)
del patient["taille"]
print(patient)
print(patient.keys())
print(patient.values())
for key, value in patient.items():
    print(key,":",value)