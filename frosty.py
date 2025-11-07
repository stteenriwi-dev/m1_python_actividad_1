#prices
Pchocolate = 4000
Pvanilla = 3500
Ptoping = 1000

print('')
print('*** BIENVENIDO A HELADERIAS FROSTY ***')
print('    $3500 ............ 1. Vanilla')
print('    $4000 ............ 2. chocolate')
print('')
desicion = input('¿Que sabor desea tomar?: ')

if(desicion == "1"):
    print('¿Desea agregar topping? S/N: ')
    print('')
    topping = input('S or N: ').lower()
    if(topping == "s" or topping == "Si"):
        pay = Pvanilla + Ptoping
        print(f'El valor a cancelar sería: {pay}')
    else:
        print(f'El valor a cancelar sería: {Pvanilla}')

elif(desicion == "2"):
    print('¿Desea agregar topping? S/N: ')
    print('')
    topping = input('S or N: ').lower()
    if(topping == "s" or topping == "Si"):
        pay = Pchocolate + Ptoping
        print(f'El valor a cancelar sería: {pay}')
    else:
        print(f'El valor a cancelar sería: {Pchocolate}')
        
else:
    print(f'Lo sentimos no tenemos en el inventario cream: {desicion}')

