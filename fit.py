#Pedir cuántos días entrenó esta semana.
days = int(input('¿Cuántos días entrenaste esta semana?: '))
points = 0

# ≥ 4 días → "¡Excelente disciplina!" + gana 1 punto de energía
if(days >= 4):
    print(f'¡Excelente disciplina! + gana 1 punto de energía')
    points = 1
    print(f'Felicidades estos son tus puntos: {points}')
# 2 o 3 → "Bien, pero puedes dar más
elif(days == 3 or days == 2):
    print(f'Bien, pero puedes dar más')
# 0 o 1 → "No aflojes, tú puedes mejorar"
elif(days == 0 or days == 1):
    print(f'No aflojes, tú puedes mejorar')
else:
    print('Sorry no tenemos valores para eso')


    