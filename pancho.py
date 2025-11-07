# Precio del pan
pan = int(300)

purchase = int(input('¿Cuantos panes desea comprar?: '))



if(purchase >= 20):
    descuento = 10
    #Calcular el total de los panes
    total_price = pan * purchase
    lessDes = total_price / descuento
    pay = total_price - descuento
    print(f'Gracias por la compra de: {purchase} panes. El descuento es de: {lessDes} y su total a pagar es de: {total_price} y con descuento {pay}')

elif(purchase >= 50):
    #Calcular el total de los panes
    descuento = 20
    
    total_price = pan * purchase
    lessDes = total_price / descuento
    pay = total_price - descuento
    print(f'Gracias por la compra de: {purchase} panes. El descuento es de: {lessDes} y su total a pagar es de: {total_price} y con descuento {pay}')

elif(purchase <= 0):
    print('Ingresaste una cantidad invalida')

else:
    descuento = 0
    total_price = pan * purchase
    pay = total_price - descuento
    print(f'Gracias por la compra de: {purchase} panes. El descuento es de: {descuento} y su total a pagar es de: {total_price} podria comprar mas panes para recibir un descuento. Total a pagar: {pay}')
