"""
Tarifa:

Menú: $12.000

Opciones bebida:

    sí → $3.000
    no → $0

Luego aplicar IVA del 8% al total final.
Mostrar valor con IVA incluido.

"""

print('')
print('*** BIENVENIDO A SABOR COLOMBIANO ***')
print('        *** MENÚ DEL DÍA ***')
print(""" 
1. Sancocho .............. $12.000
2. Bandeja Paisa .............. $12.000
3. Maduro en queso Extra .............. $12.000
4. Filete de Pescado .............. $12.000
5. Calamar .............. $12.000
6. Pulpo a la pasta .............. $12.000
7. Cangrejo Frito .............. $12.000
8. Tilapia .............. $12.000
9. Bisteck .............. $12.000
""")
food = int(input('Seleccione por el número del menú: '))



drinkQ = input('¿Desea tomar alguna bebida? S/N: ').lower()
if(drinkQ == "s"):
    iva = 15000 * 8 / 100
    price = 15000 + iva
    print(f'El precio: {price}')
else:
    iva = 12000 * 8 / 100
    price = 12000 + iva
    print(f'El precio es: {price}')