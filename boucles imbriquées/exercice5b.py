a=input("saisir un nombre ")
for j in range(1,int(a)):
    
    v=len(str(j))
    nb=0

    for i in str(j):
       c=int(i)
       b=c**v
       nb+=b
    if nb==int(j):
        print(j,"oui il s'agit")
  