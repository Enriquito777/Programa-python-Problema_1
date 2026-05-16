# Datos de estudiante   
# Nombre: Walter Rodríguez
# Grupo: 213022_143
# Programa: Ingeniería de Sistemas

# Matriz de datos del proyecto: [ID de sesión, duración de la sesión (en segundos), número de clics]
sesiones = [
    [101, 200, 9],
    [102, 150, 6],
    [103, 300, 10],
    [104, 10, 1],
    [105, 50, 2]
    ]

# Función para calcular el compromiso del usuario basado en la duración de la sesión y el número de clics
def calcular_compromiso(duracion, clics):
    # Se define el compromiso como "Alto" si la duración es mayor a 180 segundos y los clics son mayores a 8, 
    # "Bajo" si la duración es menor a 60 segundos o los clics son menores a 3, y "Medio" en cualquier otro caso.
    if duracion > 180 and clics > 8: 
        return "Alto" 
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"
    
print ("---InFORME DE COMPROMISO DE USUARIOS---")
# Se itera sobre cada sesión en la matriz de datos, se extraen los valores de duración y clics, 
# se calcula el compromiso utilizando la función definida, y se imprime el resultado para cada sesió
for sesion in sesiones:
    id_sesion = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    compromiso = calcular_compromiso(duracion, clics)
    print(f"Sesión {id_sesion}: Compromiso {compromiso}")