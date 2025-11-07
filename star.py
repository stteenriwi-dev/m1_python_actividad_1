edad = int(input('¿Cuál es tu edad?: '))


if(edad < 5 and edad > 0):
    print(f'Felicidades tienes entrada gratis. Tienes {edad} años')

elif(edad >= 5 and edad <= 11):
    print(f'Tu entrada tiene un precio de: $5.000. Tienes {edad} años')

elif(edad >= 12 and edad <= 59):
    print(f'Tu entrada tiene un precio de: $8.000. Tienes {edad} años')
    
elif(edad >= 60):
    print(f'Tu entrada tiene un precio de: $4.000. Tienes {edad} años descuento de adulto mayor')
else:
    print(f'Lo siento no tenemos entrada para tu edad')