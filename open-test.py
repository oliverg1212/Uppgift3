import csv
import os
import locale


def format_currency(value):
    return locale.currency(value,grouping=True)


def load_data(filename): 
    products = []           #lista
    with open(filename, 'r') as file:       #öppnar en fil med read-rättighet        
        reader = csv.DictReader(file)
        for row in reader:
            id = int(row['id'])
            name = row['name']
            desc = row['desc']
            price = float(row['price'])
            quantity = int(row['quantity'])
            
            products.append(
                {                   
                    "id": id,       
                    "name": name,
                    "desc": desc,
                    "price": price,
                    "quantity": quantity
                }
            )
    return products       
   


#TODO: hur gör man så funktionen load_data returnerar products istället?
#TODO: gör så man kan se en numrerad lista som börjar på 1.
#TODO: skriv en funktion som returnerar en specifik produkt med hjälp av id
#TODO: skriv en funktion som tar bort en specifik produkt med hjälp av id

locale.setlocale(locale.LC_ALL, 'sv_SE.UTF-8')  

products=load_data('db_products.csv')

os.system('cls')

place = 1

for product in products:
    print(f"{place}|{product['name']}|{product['price']}|{product['quantity']}")
    place += 1 

chocie=int(input("ange [1] för att ta fram en produkt, [2] för att ta bort en produkt"))

if chocie==1:
    while True:
        print("ange id på produkten du vill ta fram (0 för att avsluta)")
        id=int(input())
        product=products[id-1]
        print(f"{product['name']}|{product['desc']}|{format_currency(product['price'])}|{product['quantity']}")

        if id==0:
            break

else:
    while True:
        print("ange id på produkten du vill ta bort (0 för att avsluta)")
        id=int(input())
        products.pop(id-1)
        os.system('cls')
        place = 1
        for product in products:
            print(f"{place}|{product['name']}|{product['price']}|{product['quantity']}")
            place += 1
        if id==0:
            break