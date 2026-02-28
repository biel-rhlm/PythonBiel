# =========================
# MANEJO DE EXCEPCIONES
# =========================

numberOne = 5
numberTwo = "1"

# -------------------------
# Error sin control
# -------------------------
# print(numberOne + numberTwo)  # TypeError


# -------------------------
# try / except
# -------------------------
try:
    print(numberOne + int(numberTwo))
    print("No se ha producido un error")
except:
    print("Se ha producido un error")


# -------------------------
# try / except / else / finally
# -------------------------
try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")
except:
    print("Se ha producido un error")
else:
    print("La ejecución continúa correctamente")
finally:
    print("Fin del bloque de control de excepciones")


# -------------------------
# Excepciones por tipo
# -------------------------
try:
    print(numberOne + numberTwo)
except ValueError:
    print("Se ha producido un ValueError")
except TypeError:
    print("Se ha producido un TypeError")


# -------------------------
# Captura de la información del error
# -------------------------
try:
    print(numberOne + numberTwo)
except ValueError as error:
    print(error)
except Exception as my_random_error_name:
    print("Error capturado:", my_random_error_name)