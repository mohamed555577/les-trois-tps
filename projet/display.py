from management import*
from data import*
def search_product(product_id):
    global list_pharmacie_product
    if exists(product_id)!=-1:
      b=exists(product_id)
      print(list_pharmacie_product[b])
    else:
        print("product n'existe pas")
def display_most_expensive() :
    global list_pharmacie_product
    if len(list_pharmacie_product) == 0:
        print("liste vide")
        return

    d=[]
    for i in range (len(list_pharmacie_product)):
        d.append(list_pharmacie_product[i]["unit_price"])
    h=max(d)
    for i in range (len(list_pharmacie_product)):
        if h==list_pharmacie_product[i]["unit_price"]:
            print(list_pharmacie_product[i])
def display_products():
    global list_pharmacie_product
    if len(list_pharmacie_product) == 0:
        print("liste vide")
        return

    for i in range (len(list_pharmacie_product)):
        print(list_pharmacie_product[i])
def display_top_category(): 
    global list_pharmacie_product
    if len(list_pharmacie_product)==0:
        print("liste vide")
        return
    d={}
    for i in range (len(list_pharmacie_product)):
        category=list_pharmacie_product[i]["category"]
        c=0
        for j in range (len(list_pharmacie_product)):
            
            if category==list_pharmacie_product[j]["category"]:
                c+=1
        d[category]=c
    k=max(d.values())
    for category in d:
       if d[category]==k:
        print("la category qu'a plus de reference est",category,"le nombres de ses references est",k)


