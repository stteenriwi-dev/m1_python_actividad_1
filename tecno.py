"""
El usuario ingresa dos notas (0.0 - 5.0):

    Prueba técnica (70%)
    Prueba lógica (30%)

Cálculo: nota_final = (tecnica * 0.7) + (logica * 0.3)

Condiciones:

    nota_final ≥ 3 → “Aprobado”
    2 ≤ nota_final < 3 → “Revisión”
    < 2 → “Reprobado”

Validar que las notas estén en rango.
"""

note1 = float(input('Nota principal (Rango de 1 a 5 ): '))
note2 = float(input('Nota Secundaria (Rango de 1 a 5 ): '))

promedio = note1 * 0.7 + note2 * 0.3

if(promedio >= 3):
    print(f'Aprobado: {promedio}')
elif(promedio >= 2 and promedio < 3):
    print(f'Revision: {promedio}')
else:
    print(f'Reprobado: {promedio}')