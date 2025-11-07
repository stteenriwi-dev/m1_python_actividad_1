"""
Pedir edad y documento.

Reglas:

    Edad ≥ 18 → puede entrar solo si tiene documento.
    Si la edad < 18 → "Entrada denegada"
    Si tiene 18 o más pero no tiene documento → "Debe presentar documento"
"""
while True:
    year = int(input('¿Cual es tu edad?: '))

    if(year >= 18 and year > 0 and year !=""):
        print(f'Porfavor ingresa un documento')
        document = input('¿Cual es tu documento?: ')

        if(document == ""):
            print(f'No puedes entrar sin un documento')
            continue
        else:
            print(f'Puedes entrar tienes: {year} con tu documento: {document}')
            break

    elif(year < 18):
        print(f'NO puedes entrar por tener: {year} menor a 18')
        break
    
    else:
        print(f'Felicidades puedes entrar tienes: {year} con documento de: {document}')
        