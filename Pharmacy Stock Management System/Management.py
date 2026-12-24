from data import *
# Recherche l'indice d'un produit à partir de son product_id ; retourne -1 s'il n'existe pas
def product_exists(product_id):
    global products
    target_id = product_id.strip().upper()
    for i in range(len(products)):
        if products[i]["product_id"].strip().upper() == target_id:
            return i
    return -1

# Ajoute un nouveau produit uniquement si son identifiant est unique, puis met à jour le fichier
def add_product(product):
    global products
    # Check that unit_price is strictly positive and quantity is not negative
    
    if product["unit_price"] == 0:
        print("Erreur : le prix unitaire doit être strictement positif.")
        return
    if product["quantity"] < 0:
        print("Erreur : la quantité ne peut pas être négative.")
        return


    index = product_exists(product["product_id"])
    if index == -1:
        products.append(product)
        save_data()
        print("Le produit a été ajouté.")
    else:
        # Refuse l'insertion pour garantir l'unicité de la référence produit
        print("Un produit portant cet identifiant existe déjà.")

# Supprime un produit existant selon son identifiant ; affiche une erreur s'il est introuvable
def delete_product(product_id):
    global products
    index = product_exists(product_id)
    if index != -1:
        del products[index]
        save_data()
        print("Le produit a été supprimé.")
    else:
        print("Erreur : produit introuvable.")

# Augmente ou diminue le stock tout en empêchant une quantité finale négative
def update_quantity(product_id, quantity_change):
    global products
    index = product_exists(product_id)
    if index != -1 :
        s = products[index]["quantity"] + quantity_change
        if s < 0 :
            # Empêche de descendre sous zéro en stock
            print("Erreur : la quantité en stock ne peut pas être négative.")
        else:
            products[index]["quantity"] = s
            save_data()
            print("La quantité est mise à jour.")
            
    else :
        print("Erreur : produit introuvable.")
