# ============================================
# Profesora: Geraldin López
# Alumno: biel
# Asignatura: MÓDULO OPTATIVO
# Actividad práctica: Conociéndome con Python
# Archivo: actividad_conociendome.py
# ============================================

# --------------------------------------------
# PARTE 1 – Datos personales
# --------------------------------------------

# Variables personales
nombre_completo = "Biel Ramos"     # str
edad = 20                          # int
es_estudiante = True               # bool

# Mostrar información personalizada
print("Mi nombre es:", nombre_completo)
print("Tengo", edad, "años")
print("¿Soy estudiante?", es_estudiante)

# Mostrar tipos de datos
print(type(nombre_completo))
print(type(edad))
print(type(es_estudiante))

# Cambiamos el valor de una variable
edad = 21
print("Edad actualizada:", edad)

print("\n--------------------------------------------")

# --------------------------------------------
# PARTE 2 – Gustos personales
# --------------------------------------------

# Pedimos datos al usuario
gusto1 = input("Dime algo que te guste: ")
gusto2 = input("Dime otra cosa que te guste: ")
gusto3 = input("Dime una última cosa que te guste: ")

# Lista de gustos
gustos = [gusto1, gusto2, gusto3]

# Mostrar lista y longitud
print("Mis gustos son:", gustos)
print("Número de gustos:", len(gustos))

# Repetimos la lista
gustos_modificados = gustos * 2
print("Gustos repetidos:", gustos_modificados)

# Observación:
# Al multiplicar una lista por 2, Python repite sus elementos en el mismo orden.

print("\n--------------------------------------------")

# --------------------------------------------
# PARTE 3 – Comidas favoritas
# --------------------------------------------

# Tupla de comidas
comidas_favoritas = ("Pizza", "Pasta", "Sushi")

print("Comidas favoritas:", comidas_favoritas)

# Intento de modificación (comentado porque da error)
# comidas_favoritas[0] = "Hamburguesa"

# Lo que sucede:
# Python da error porque las tuplas son inmutables, no se pueden modificar.

print("Número de comidas:", len(comidas_favoritas))

print("\n--------------------------------------------")

# --------------------------------------------
# PARTE 4 – Conjunto de números
# --------------------------------------------

numeros = {1, 2, 2, 3, 4, 4, 5}
print("Conjunto de números:", numeros)

# Agregamos un número usando unión
numeros = numeros | {6}
print("Conjunto actualizado:", numeros)

# Observación:
# Los conjuntos no permiten valores duplicados, por eso solo aparecen una vez.

print("\n--------------------------------------------")

# --------------------------------------------
# PARTE 5 – Tipos de datos y resumen
# --------------------------------------------

print(type(nombre_completo))
print(type(gustos))
print(type(comidas_favoritas))
print(type(numeros))

# Lista resumen con diferentes estructuras
resumen = [gustos, comidas_favoritas, numeros]
print("Resumen:", resumen)

# Observación:
# Una lista puede contener distintos tipos de datos y estructuras.

print("\n--------------------------------------------")

# --------------------------------------------
# PARTE 6 – Reto de lógica
# --------------------------------------------

# Usamos la edad definida antes
if edad < 18:
    print("Eres menor de edad")
elif edad >= 18 and edad <= 30:
    print("Eres joven")
else:
    print("Eres adulto")

# Explicación:
# El programa evalúa la edad en orden.
# Solo se ejecuta el primer bloque cuya condición sea verdadera.

print("\n--------------------------------------------")

# --------------------------------------------
# PARTE 7 – Reflexión (respuestas en comentarios)
# --------------------------------------------

# 1. input() devuelve siempre un string (str)
# 2. El conjunto no muestra duplicados porque solo almacena valores únicos
# 3. Una lista es mutable y una tupla es inmutable
# 4. Los conjuntos no mantienen orden, puede cambiar en cada ejecución
# 5. Las listas permiten cambios porque son mutables; las tuplas no
# 6. Los conjuntos son útiles para eliminar duplicados y búsquedas rápidas
# 7. if, elif y else se usan en orden para que solo se ejecute una condición
