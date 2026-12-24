from data import *
from Management import product_exists
# Recherche un produit par référence et affiche ses champs, ou signale son absence
def search_product(product_id):
    global products
    index = product_exists(product_id)
    if index != -1 :
        print("-----------------------------")
        for key , value in products[index].items() :
            print(key,":", value)
    else :
        print("Erreur : produit introuvable")

# Affiche le ou les produits ayant le prix unitaire maximal (gère la liste vide et les ex æquo)
def display_most_expensive():
    global products
    if len(products) == 0:
        print("Il n'y a pas de données.")
        return
# Récupère tous les prix unitaires pour déterminer le maximum
    D = []
    for i in range(len(products)):
        D.append(products[i]["unit_price"])
    m = max(D)
    # Regroupe tous les produits qui atteignent ce prix maximum
    noms = ""
    for i in range(len(products)):
        if products[i]["unit_price"] == m:
            if noms != "":
                noms += ", "
            noms += products[i]["name"]
    print("Le produit le plus cher est", noms, "dont le prix est de", m, "DH")

# Affiche l'ensemble des produits présents dans le stock ou un message si la liste est vide
def display_products():
    global products
    x = len(products)
    if x > 0 :
        for i in range(x):
            print("Référence unique:", products[i]["product_id"])
            print("Nom du produit :", products[i]["name"])
            print("Catégorie :", products[i]["category"])
            print("Prix unitaire :", products[i]["unit_price"])
            print("Quantité en stock :", products[i]["quantity"])
            print("--------------------------------------------------")
    else : 
        print("Il n'y a pas de données.")

# Calcule le nombre de références par catégorie et affiche la/les catégorie(s) la/les plus représentée(s)
def  display_top_category() :
    global products 
    if len(products) == 0:
        print("Il n'y a pas de données.")
        return

    H = {}
    for i in range(len(products)):
        category= products[i]["category"]
        c = 0
        for j in range(len(products)):
            if products[j]["category"] == category :
                c += 1
        H[category] = c
    top_count = max(H.values())
    for category in H:
        if H[category] == top_count:
            print("la catégorie contenant le plus de références:", category)    