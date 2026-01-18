# ============================================
# Práctica Condicionales en Python
# Empresa: NexoraTech
# Profesora: Geraldin López
# Alumno:_ Biel ramos
# ============================================

# --------------------------------------------
# 1. Condición simple (if)
# --------------------------------------------
# Registro de horas trabajadas

horas_trabajadas = 8

if horas_trabajadas > 0:
    print("Las horas fueron registradas correctamente.")


# --------------------------------------------
# 2. Uso de if y else
# --------------------------------------------
# Control de puntualidad

hora_llegada = 9  # hora en formato 24h

if hora_llegada <= 9:
    print("El empleado llega a tiempo.")
else:
    print("El empleado llega tarde.")


# --------------------------------------------
# 3. Operadores lógicos (and)
# --------------------------------------------
# Rango permitido de horas trabajadas

horas_dia = 10

if horas_dia >= 0 and horas_dia <= 12:
    print("Horas dentro del rango permitido.")
else:
    print("Número de horas no válido.")


# --------------------------------------------
# 4. Uso de elif
# --------------------------------------------
# Clasificación del retraso

minutos_retraso = 12

if minutos_retraso == 0:
    print("Empleado puntual.")
elif minutos_retraso <= 10:
    print("Retraso leve.")
elif minutos_retraso <= 30:
    print("Retraso moderado.")
else:
    print("Retraso grave.")


# --------------------------------------------
# 5. Strings en condicionales
# --------------------------------------------
# Motivo de ausencia

motivo_ausencia = "Cita médica"

if motivo_ausencia:
    print("Motivo de la ausencia registrado.")
else:
    print("No se ha registrado el motivo de la ausencia.")


# --------------------------------------------
# 6. Uso de not
# --------------------------------------------
# Registro de hora de salida

hora_salida = ""

if not hora_salida:
    print("Aviso: no se ha registrado la hora de salida.")
else:
    print("Hora de salida registrada correctamente.")
