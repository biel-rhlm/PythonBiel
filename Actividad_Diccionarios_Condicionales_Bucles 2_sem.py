# ============================================
# Actividad práctica Python
# Diccionarios, Condicionales y Bucles
# DAM
#Alumno: Biel Ramoss
# Profesora: Geraldin López
# ============================================

# Diccionario principal de alumnos
alumnos = {}

# --------------------------------------------
# PARTE 1 – Crear alumnos
# --------------------------------------------
alumnos["ana"] = {
    "edad": 19,
    "curso": "DAM2",
    "lenguajes": {"Python", "Java"},
    "nota": 7.5
}

alumnos["luis"] = {
    "edad": 18,
    "curso": "DAM1",
    "lenguajes": {"C", "Python"},
    "nota": 6.2
}

alumnos["maria"] = {
    "edad": 20,
    "curso": "ASIR2",
    "lenguajes": {"Java", "SQL"},
    "nota": 9.1
}

# --------------------------------------------
# Función para calcular calificación
# PARTE 3 – Condicionales sobre notas
# --------------------------------------------
def obtener_calificacion(nota):
    if nota < 5:
        return "Suspenso"
    elif nota < 7:
        return "Aprobado"
    elif nota < 9:
        return "Notable"
    else:
        return "Sobresaliente"

# --------------------------------------------
# PARTE 2 – Mostrar alumnos
# --------------------------------------------
def mostrar_alumnos():
    for nombre, datos in alumnos.items():
        print(f"\nAlumno: {nombre.capitalize()}")
        print(f"Edad: {datos['edad']}")
        print(f"Curso: {datos['curso']}")
        print(f"Lenguajes: {', '.join(datos['lenguajes'])}")
        print(f"Nota media: {datos['nota']} ({obtener_calificacion(datos['nota'])})")

# --------------------------------------------
# PARTE 4 – Filtrar alumnos
# --------------------------------------------
def mostrar_filtrados():
    print("\nAlumnos mayores de 18 años y nota >= 7:")
    for nombre, datos in alumnos.items():
        if datos["edad"] > 18 and datos["nota"] >= 7:
            print(f"- {nombre.capitalize()} ({datos['nota']})")

# --------------------------------------------
# PARTE 6 – Buscar alumno
# --------------------------------------------
def buscar_alumno():
    nombre = input("Introduce el nombre del alumno: ").lower()

    if nombre in alumnos:
        datos = alumnos[nombre]
        print(f"\nAlumno: {nombre.capitalize()}")
        print(f"Edad: {datos['edad']}")
        print(f"Curso: {datos['curso']}")
        print(f"Lenguajes: {', '.join(datos['lenguajes'])}")
        print(f"Nota media: {datos['nota']} ({obtener_calificacion(datos['nota'])})")
    else:
        print("Alumno no encontrado.")

# --------------------------------------------
# PARTE 7 y 8 – Añadir alumno + break con "salir"
# --------------------------------------------
def añadir_alumno():
    nombre = input("Nombre del alumno (o 'salir' para volver): ").lower()

    if nombre == "salir":
        return  # Vuelve al menú sin añadir nada

    edad = int(input("Edad: "))
    curso = input("Curso: ")
    lenguajes = input("Lenguajes (separados por comas): ")
    nota = float(input("Nota media: "))

    # Convertir lenguajes a set
    set_lenguajes = set(l.strip() for l in lenguajes.split(","))

    alumnos[nombre] = {
        "edad": edad,
        "curso": curso,
        "lenguajes": set_lenguajes,
        "nota": nota
    }

    print("Alumno añadido correctamente.")

# --------------------------------------------
# RETO FINAL – Media de notas
# --------------------------------------------
def media_notas():
    if not alumnos:
        return 0

    suma = 0
    for datos in alumnos.values():
        suma += datos["nota"]

    return suma / len(alumnos)

# --------------------------------------------
# PARTE 5 – Menú con while
# --------------------------------------------
while True:
    print("\n--- MENÚ ---")
    print("1. Mostrar alumnos")
    print("2. Buscar alumno")
    print("3. Añadir alumno")
    print("4. Mostrar alumnos filtrados")
    print("5. Mostrar media de notas")
    print("6. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        mostrar_alumnos()
    elif opcion == "2":
        buscar_alumno()
    elif opcion == "3":
        añadir_alumno()
    elif opcion == "4":
        mostrar_filtrados()
    elif opcion == "5":
        print(f"Media de notas: {media_notas():.2f}")
    elif opcion == "6":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida.")
