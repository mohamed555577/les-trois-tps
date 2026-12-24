phrase = input("Entrez une phrase relative au domaine biomédical : ")

print("Majuscules :", phrase.upper())

print("Minuscules :", phrase.lower())

print("Nombre de caractères :", len(phrase))

mots = phrase.split()
print("Nombre de mots :", len(mots))

voyelles = "aeiouyàâäéèêëîïôöùûüÿ"
nb_voyelles = 0
for caractere in phrase.lower():
    if caractere in voyelles:
        nb_voyelles += 1
print("Nombre de voyelles :", nb_voyelles)

for mot in mots:
    print(mot)

mot_le_plus_long = max(mots, key=len)
print("Mot le plus long :", mot_le_plus_long)