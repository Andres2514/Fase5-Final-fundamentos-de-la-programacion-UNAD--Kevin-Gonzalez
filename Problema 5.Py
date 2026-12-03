# Programa para calcular las horas semanales de un equipo
 
# Cada fila es una persona: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
equipo = [
    ["Ana",    9, 8, 10, 9, 8],
    ["Luis",   8, 8, 8, 8, 8],
    ["María",  10, 9, 9, 10, 8],
    ["Carlos", 7, 8, 8, 7, 6],
]
 
 
# Función 1: suma las horas de los 5 días
def calcular_total(persona):
    total = 0
    for dia in range(1, 6):      # posiciones 1 a 5 (de lunes a viernes)
        total = total + persona[dia]
    return total
 
 
# Función 2: decide el tipo de jornada según el total
def clasificar_jornada(total):
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"
 
 
# Recorremos a cada persona y mostramos los resultados
for persona in equipo:
    nombre = persona[0]
    total = calcular_total(persona)
    jornada = clasificar_jornada(total)
 
    print("Nombre:", nombre)
    print("Total de horas:", total)
    print("Jornada:", jornada)
    print("-----------------")
