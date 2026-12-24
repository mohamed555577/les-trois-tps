patient=("p001","ahmed",25,1.75,70.5)
print(patient)
print(patient[0])
print(patient[1])
print(patient[2])
print("taille",patient[3],"poid",patient[4])
print(len(patient))
cte=0
for i in range (len(patient)):
    if patient[i]=="ahmed":
        cte=1
if cte ==1:
    print("ahmed exicte dans le tuple")
else:
    print("ahmed n'exicte paas dans le tuple")
% dans le tuple on peut pas change un elemant  %
