import os
products = []

# cette fonction charge les données des produits pharmaceutiques à partir d'un fichier texte
def load_data():
    global products
    if not os.path.exists("pharmacy.txt"):
        return
    with open('pharmacy.txt', 'r') as file:
        for line in file:
            product_id, name, category, unit_price, quantity = line.strip().split(",")
            product = {
                "product_id": product_id,
                "name": name,
                "category": category,
                "unit_price": float(unit_price),
                "quantity": int(quantity)
            }
            products.append(product)


# cette fonction sauvegarde les données des produits pharmaceutiques dans un fichier texte
def save_data():
    with open('pharmacy.txt', 'w') as file:
        for product in products:
            # Réécrit chaque enregistrement sur une ligne séparée par des virgules
            line = f"{product['product_id']},{product['name']},{product['category']},{product['unit_price']},{product['quantity']}\n"
            file.write(line)