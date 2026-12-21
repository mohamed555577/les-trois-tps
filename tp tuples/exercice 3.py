apparail1=(72,75,78,80)
apparail2=(74,76,79,82)
if sum(apparail1)>sum(apparail2):
        print ("tuple 1 est superieur")
else:
        print("tuple 2 superieur")
c=apparail1+apparail2
print(c)
print ("l'apparail1",apparail1)
print("l'apparail2",apparail1)
c=sum(apparail1)/4
print("la moyenne de app1 est",c)
d=sum(apparail2)/4
print("la moyenne de app2 est",d)
if d<c: 
    print("moy de 1 sup")
else :
    print("moy de l'app 2 est sup")
