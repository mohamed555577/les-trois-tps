from data import *
from Management import *
from display import *

# Codes ANSI pour mettre en valeur le titre du programme dans le terminal
green = "\033[32m"
reset = "\033[0m"

# Affiche les options du menu interactif de gestion du stock en pharmacie
def main():
    print("_______________________________________________________")
    print("\t1. Ajouter un produit")
    print("\t2. Supprimer un produit")
    print("\t3. Rechercher un produit")
    print("\t4. Afficher le produit le plus cher")
    print("\t5. Afficher tout le stock")
    print("\t6. Modifier la quantité en stock")
    print("\t7. Afficher la catégorie la plus représentée")
    print("\n0. Quitter")
    print("_______________________________________________________")

# Charge les données existantes au démarrage avant de lancer la boucle interactive    
load_data()
print(green,"===================SYSTÈME DE GESTION DES STOCKS EN PHARMACIE===================",reset)


# Boucle principale du menu contrôlée avec match-case
while True :
    main()
    choice = input("Saisissez votre choix (0-7) :")
    match choice :
        case "1":
            # Saisie des informations du produit et construction du dictionnaire associé
            product_id = input("Entrer l'ID de produit:")
            name = input("Entrer le Nom de produit:")
            category = input("Entrer la catégorie de produit:")
            unit_price = float(input("Entrer le prix d'unite de produit:"))
            quantity = int(input("Entrer la quantity de produit:"))
            product = {
                "product_id": product_id,
                "name": name,
                "category": category,
                "unit_price": float(unit_price),
                "quantity": int(quantity)
            }
            add_product(product)
        case "2":
            product_id = input("Entrer l'ID de produit:")
            delete_product(product_id)
        case "3":
            product_id = input("Entrer l'ID de produit:")
            search_product(product_id)
        case "4":
            display_most_expensive()
        case "5":
            display_products()
        case "6":
            # Une valeur négative de quantity_change retire du stock ; une valeur positive en ajoute
            product_id = input("Entrer l'ID de produit:")
            quantity_change = int(input("Entrer la quantité du produit à ajouter (utilisez un nombre négatif pour en retirer) :"))
            update_quantity(product_id, quantity_change)
        case "7":
            display_top_category()
        case "0":
            print("Exiting the program.")
            break
        case _ :
            print("Choix invalide. Veuillez réessayer.")