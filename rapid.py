""" 
Tarifa:

    0 a 5 horas: $2.000 x hora

        5 horas: $2.000 x hora + multa fija de $5.000

Validar horas:

    No permitir números negativos.

Mostrar valor total.
"""

time = int(input('¿Cuántas horas de servicio?: 1 o 2 o ... :'))
simplePrice = time * 2000

if(time > 0 and time < 5):
    """  finalPrice = priceStatic """
    print(f'Gracias por preferirnos, el valor seria: {simplePrice}')
elif(time == 0):
    print(f'Gracias por preferirnos, el valor seria: 2000')
elif(time <= 0):
    print('Felicidades acabas de buggear el sistema')
else:
    penalty = 5000 + simplePrice
    print(f'Gracias por preferirnos, el valor seria: {penalty}')

    

