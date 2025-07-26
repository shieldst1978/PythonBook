pizzas = ["margherita", "hawaiian", "pollo ad astra"]
friend_pizzas = pizzas[:]
pizzas.append("diavolo")
friend_pizzas.append("funghi del bosco")
for pizza in pizzas:
    print (f" I love {pizza} pizza")
for pizza in friend_pizzas:
    print (f" They love {pizza} pizza")

