patients={"p001":{"nom":"ahmed","age":25,"temperature":37.1},"p002":{"nom":"sara","age":30,"temperature":36.8},"p003":{"nom":"youssef","age":40,"temperature":37.5}}
print(patients)
print(patients["p002"]["nom"])
print(patients["p003"]["temperature"])
patients["p004"]={"nom":"leo","age":41,"temperature":35}
print(patients)
patients["p001"]={"nom":"ahmed","age":17,"temperature":37.1}
print(patients)

h=0
for patient in patients.values():
    h=h+patient["temperature"]
k=h/len(patients)
print(f"la temperature moyenne est{k:.2f}")
l=[]
for patient in patients.values():
    if patient["temperature"]>37.0:
        l.append(patient["nom"])
print(l)
print(len(patients))
