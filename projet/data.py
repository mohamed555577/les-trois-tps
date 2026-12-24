import os

list_pharmacie_product= []
# ce fonction charge les données des produits pharmaceutiques à partir d'un fichier texte

def load_data():
    global list_pharmacie_product
    if not os.path.exists("pharmacie.txt"):
        return 
    with open('pharmacie.txt', 'r') as file:
        for line in file:
            product_id, name, category, unit_price, quantity = line.strip().split(",")
            product = {
                "product_id": product_id,
                "name": name,
                "category": category,
                "unit_price": float(unit_price),
                "quantity": int(quantity)
            }
            list_pharmacie_product.append(product)
def save_data():
    with open ("pharmacie.txt","w") as f:
        for product in list_pharmacie_product:
            line =f"{product['product_id']},{product['name']},{product['category']},{product['unit_price']},{product['quantity']}\n"
            f.write(line)