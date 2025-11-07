""" 
Libro cuesta $25.000.

    Si es estudiante → 15% descuento
    Si además tiene cupón "LIBRO10" → 10% adicional sobre el valor ya descontado

Validar:

    Si no es estudiante, el cupón no aplica.
    Si ingresa cupón incorrecto, ignorarlo.

Mostrar total.
"""

offertStudent = 15
valid = "LIBRO10" #Agregar 10% de descuento adicional sobre el valor ya descontado
priceBook = 25000

# Comienzo del bucle
on = True
while on:
    isStudent = input('¿Eres Estudiante? S/N: ').lower()
    
    if(isStudent == "s"):
        pay =  priceBook * offertStudent / 100
        desicion = input('¿Desea agregar cupon? S/N: ').lower()
        if(desicion == "s"):
            cupon = input('Porfavor digite su cupón: ')
            if(cupon == valid):
                valueTotal = pay * 0.10
                print(f'Felicidades su cupon es valido para 10% mas de descuento el total es: {valueTotal / 100}')
                break
            else:
                print(f'Lo sentimos ese cupon no es valido, Intente nuevamente')
                continue
        else:
            print(f'El precio que debe de pagar es: {pay}')
            break
    else:
        print(f'El precio es: {priceBook}')
        follow = input('¿Deseas Continuar? S/N: ').lower()
        if(follow == "s"):
            on = True
        else:
            on = False