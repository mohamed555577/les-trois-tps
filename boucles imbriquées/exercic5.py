a=input("saisir un nombre ")
v=len(a)
nb=0
for i in a:
    c=int(i)
    b=c**v
    nb+=b
if nb==int(a):
    print("oui il s'agit")
else:
    print("non")