# ============================================
# Actividad: comparacion_cadenas.py
# Profesora: Geraldin López
#Alñumno: biel ramos
# ============================================

# --------------------------------------------
# PARTE 1 – Comparaciones de cadenas
# --------------------------------------------

print("Hola" > "Python")     # False
print("Hola" < "Python")     # True
print("Hola" >= "Hola")      # True
print("Hola" <= "Python")    # True
print("Hola" == "Hola")      # True
print("Hola" != "Python")    # True

# --------------------------------------------
# PARTE 2 – Resultados observados
# --------------------------------------------
# "Hola" > "Python"      → False
# "Hola" < "Python"      → True
# "Hola" >= "Hola"       → True
# "Hola" <= "Python"     → True
# "Hola" == "Hola"       → True
# "Hola" != "Python"     → True

# --------------------------------------------
# PARTE 3 – Explicación de comparaciones
# --------------------------------------------
# Python compara cadenas carácter por carácter usando valores Unicode (ASCII).
# Se compara primero la primera letra de cada palabra.
# 'H' tiene un valor menor que 'P', por eso "Hola" < "Python" es True.

# --------------------------------------------
# PARTE 4 – Comparación con minúsculas
# --------------------------------------------

print("Hola" == "hola")  # False

# Explicación:
# 'H' (mayúscula) y 'h' (minúscula) tienen valores Unicode distintos.

# --------------------------------------------
# PARTE 5 – Uso de ord()
# --------------------------------------------

print(ord("H"))  # 72
print(ord("P"))  # 80

# Estos números representan el valor Unicode (ASCII) de cada carácter.
# Python usa estos valores para comparar textos.

# --------------------------------------------
# PARTE 6 – Más ejemplos de comparación
# --------------------------------------------

print("a" < "b")         # True
print("Z" < "a")         # True
print("Casa" > "casa")   # False
print("Python" > "Py")   # True

# --------------------------------------------
# PARTE 7 – Explicación final
# --------------------------------------------
# "a" < "b":
#   'a' tiene un valor menor que 'b'

# "Z" < "a":
#   Las letras mayúsculas tienen valores menores que las minúsculas

# "Casa" > "casa":
#   'C' (mayúscula) tiene un valor menor que 'c' (minúscula), por eso es False

# "Python" > "Py":
#   Python compara carácter a carácter.
#   "Py" es más corta, pero las letras coinciden hasta que "Python" tiene más caracteres,
#   por eso se considera mayor.
