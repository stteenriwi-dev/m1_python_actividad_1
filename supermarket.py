"""
Cada producto cuesta $2.000.

Reglas:

        30 unidades → 15% descuento

        10 unidades → 5% descuento

    Si el total después del descuento es < $50.000 → agregar $5.000 de envío

Calcular total final.
"""

priceProduct = 2000

quantity = int(input('¿Cuantos productos lleva?: '))
price = quantity * priceProduct

if(quantity >= 30):
    offert = price * 1.5 / 100
    value = price - offert
    if(value < 50000):
        print(f'El precio es: {price - offert + 5000}')
    else:
        print(f'El precio es: {price - offert}')
elif(quantity <= 10 and quantity > 0):
    offert = price * 0.5 / 100
    value = price - offert
    if(value < 50000):
        print(f'El precio es: {price - offert + 5000}')
    else:
        print(f'El precio es: {price - offert}')
elif(quantity <= 0):
    print('Lo sentimos debes seleccionar al menos 1 producto para recibir el servicio')
else:
    offert = price * 0.2 / 100
    print(f'El precio es: {price - offert} el descuento es de: {offert}')

