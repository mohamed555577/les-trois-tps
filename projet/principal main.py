from management import *
from data import*
from display import*
def main():
    print("\t1.add a product")
    print("\t2.delete a product")
    print("\t3.search  a product")
    print("\t4.display the product with the highest price")
    print("\t5.display all products")
    print("\t6.modifier la quantite en stok")
    print("\t7.la category la plus presenté")
    print("\t0.quitter")
    print("=====================================")
    print("welcome to the pharmacie management system")
load_data()
while True:
  main()
  choice =input("enter your choice (0_7)")
  match choice:
    case "1":
        product_id=input("entre product_id")
        name=input("entre name")
        category=input("entre la category")
        unit_price=float(input("entrer number le prix"))
        quantity=int(input("entrer la quantity"))
        product={"product_id":product_id,"name":name,"category":category,"unit_price":unit_price,"quantity":quantity}
        add_product(product)
    case"2":
        product_id=input("entre product_id")
        delet_product(product_id)
    case"3":
        product_id=input("entre product_id")
        search_product(product_id)
    case"4":
        display_most_expensive()
    case"5":
        display_products()
    case"6":
        product_id=input("entre product_id du product que tu veut modifier")
        quantity=int(input("entrer le nombres de product que tu veux ajouter"))
        update_quantity(product_id,quantity)

        
    case"7":
        display_top_category()
    case"0":
        print("fin de programe")
        break
    case _:
        print("invalid choice ,essayer une autre fois")
