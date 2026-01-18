# ============================================
# Mini-proyecto: Gestor básico de IILERNA
# Archivo: Iilerna_listas.py
# Profesora: Geraldin López
# Curso: DAM
# Alumno: Biel Ramos
# 
# ============================================

# ------------------------------------------------
# DATOS INICIALES (listas paralelas)
# ------------------------------------------------

alumnos = [
    "ana", "luis", "maria", "ana", "pedro",
    "lucia", "juan", "sofia", "carlos", "maria"
]

edades = [18, 20, 22, 19, 25, 21, 23, 20, 24, 22]

cursos = [
    "DAM1", "DAM2", "DAW1", "DAM1", "DAW2",
    "DAM2", "DAW1", "DAM1", "DAW2", "DAM2"
]

# ------------------------------------------------
# MÓDULOS Y PROFES (listas paralelas)
# ------------------------------------------------

modulos = ["Programación", "BBDD", "Sistemas", "Lenguajes", "Entornos", "Redes"]
profes = ["Ana López", "Carlos Ruiz", "Laura Pérez", "Marta Gil", "David Soto", "Raúl Martín"]

# ------------------------------------------------
# MATRÍCULAS
# ------------------------------------------------

matriculas = ["M001", "M002", "M003", "M001", "M004", "M005", "M002", "M006"]

# ------------------------------------------------
# A. ALTAS, BAJAS Y CAMBIOS
# ------------------------------------------------

# Alta de alumno
def alta_alumno():
    nombre = input("Nombre: ").lower()
    edad = int(input("Edad: "))
    curso = input("Curso: ")
    alumnos.append(nombre)
    edades.append(edad)
    cursos.append(curso)
    print("Alumno añadido correctamente")

# Baja de alumno (primera coincidencia)
def baja_alumno():
    nombre = input("Nombre a eliminar: ").lower()
    if nombre in alumnos:
        idx = alumnos.index(nombre)
        alumnos.remove(nombre)          # remove
        edades.pop(idx)                 # pop
        cursos.pop(idx)
        print("Alumno eliminado")
    else:
        print("Alumno no encontrado")

# Cambio de curso
def cambiar_curso():
    nombre = input("Nombre del alumno: ").lower()
    try:
        idx = alumnos.index(nombre)
        nuevo_curso = input("Nuevo curso: ")
        cursos[idx] = nuevo_curso
        print("Curso actualizado")
    except ValueError:
        print("Alumno no encontrado")

# ------------------------------------------------
# B. CONSULTAS Y LISTADOS
# ------------------------------------------------

# Listado por curso
def listado_por_curso():
    curso_buscar = input("Curso a buscar: ")
    for i in range(len(alumnos)):
        if cursos[i] == curso_buscar:
            print(alumnos[i], "-", edades[i])

# Top edades (sin modificar la original)
def top_edades():
    copia = edades.copy()
    copia.sort()
    print("Edad mínima:", copia[0])
    print("Edad máxima:", copia[-1])

# Conteo de repetidos
def contar_nombre():
    nombre = input("Nombre a contar: ").lower()
    print("Aparece", alumnos.count(nombre), "veces")

# Búsqueda de módulo
def buscar_modulo():
    nombre = input("Nombre del módulo: ")
    try:
        idx = modulos.index(nombre)
        print("Índice:", idx)
        print("Profesor:", profes[idx])
    except ValueError:
        print("Módulo no encontrado")

# ------------------------------------------------
# C. OPERACIONES CON LISTAS
# ------------------------------------------------

# Unión de grupos
alumnos_DAM = ["ana", "luis", "lucia"]
alumnos_DAW = ["pedro", "juan", "sofia"]
alumnos_totales = alumnos_DAM + alumnos_DAW

# Reverso y slicing
def reverso_y_slicing():
    copia = alumnos.copy()
    copia.reverse()
    print("Alumnos al revés:", copia)
    print("Primeros 5 alumnos:", alumnos[:5])

# Limpieza controlada
def limpieza_matriculas():
    copia = matriculas.copy()
    copia.clear()
    print("Copia vacía:", copia)
    print("Original intacta:", matriculas)

# ------------------------------------------------
# D. MINI-REPORTES
# ------------------------------------------------

# Resumen IILERNA
def resumen_iilerna():
    print("Total alumnos:", len(alumnos))
    print("Total módulos:", len(modulos))
    print("Total matrículas:", len(matriculas))
    print("DAM1:", cursos.count("DAM1"))
    print("DAM2:", cursos.count("DAM2"))
    print("DAW1:", cursos.count("DAW1"))
    print("DAW2:", cursos.count("DAW2"))

# Profes y módulos
def profes_y_modulos():
    for i in range(len(modulos)):
        print(profes[i], "→", modulos[i])

# Edades por tramo
def edades_por_tramo():
    menor20 = 0
    entre20y24 = 0
    mayor25 = 0

    for edad in edades:
        if edad < 20:
            menor20 += 1
        elif 20 <= edad <= 24:
            entre20y24 += 1
        else:
            mayor25 += 1

    print("<20:", menor20)
    print("20-24:", entre20y24)
    print(">=25:", mayor25)

# Normalizador de nombres
def normalizar_nombres():
    for i in range(len(alumnos)):
        alumnos[i] = alumnos[i].capitalize()
    print("Nombres normalizados")

# Depurador de duplicados (sin set)
def eliminar_duplicados():
    sin_repetidos = []
    for nombre in alumnos:
        if nombre not in sin_repetidos:
            sin_repetidos.append(nombre)
    print("Lista sin duplicados:", sin_repetidos)

# ------------------------------------------------
# MENÚ
# ------------------------------------------------

while True:
    print("\n--- MENÚ IILERNA ---")
    print("1. Alta alumno")
    print("2. Baja alumno")
    print("3. Cambio de curso")
    print("4. Listado por curso")
    print("5. Top edades")
    print("6. Contar nombre")
    print("7. Buscar módulo")
    print("8. Resumen IILERNA")
    print("9. Salir")

    opcion = input("Elige opción: ")

    if opcion == "1":
        alta_alumno()
    elif opcion == "2":
        baja_alumno()
    elif opcion == "3":
        cambiar_curso()
    elif opcion == "4":
        listado_por_curso()
    elif opcion == "5":
        top_edades()
    elif opcion == "6":
        contar_nombre()
    elif opcion == "7":
        buscar_modulo()
    elif opcion == "8":
        resumen_iilerna()
    elif opcion == "9":
        print("Saliendo del programa")
        break
    else:
        print("Opción no válida")
