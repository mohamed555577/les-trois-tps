from data import*
def exists(product_id):
    for i in range(len(list_pharmacie_product)):
        if product_id==list_pharmacie_product[i]["product_id"]:
            return i
        
    return -1
def add_product(product):
    
    global list_pharmacie_product
    product_id= product["product_id"]
    if exists(product_id)==-1:
            list_pharmacie_product.append(product) 
            save_data() 
            print("le product est ajouté")
    else:
          
        print("le product est deja dans la liste")
def delet_product(product_id):
    global list_pharmacie_product
    if exists(product_id)!=-1:
       l=exists(product_id)
       list_pharmacie_product.pop(l)
       save_data()
       print("le product est suprimé")
    else:
        print("le product n'existe pas") 
def update_quantity(product_id,quantity):
    global list_pharmacie_product
    if exists(product_id)!=-1:
        m=exists(product_id)
        new_q=list_pharmacie_product[m]["quantity"]+quantity
        if new_q<0:
            print("demande invalide")
        else:
            list_pharmacie_product[m]["quantity"]=new_q
            save_data()
            print ("demande valide")

    else:
        print("demande invalide")




