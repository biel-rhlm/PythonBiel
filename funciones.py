# =========================
# FUNCIONES EN PYTHON
# =========================

# -------------------------
# Función básica
# -------------------------
def my_function():
    print("Esto es una función")

my_function()
my_function()
my_function()


# -------------------------
# Función con parámetros
# -------------------------
def sum_two_values(first_number, second_number):
    print(first_number + second_number)

sum_two_values(5, 7)
sum_two_values(54754, 71231)
sum_two_values(1.4, 5.2)  # tipo float


# -------------------------
# ¿Por qué "5" + "7" = "57"?
# -------------------------
sum_two_values("5", "7")  # concatena strings


# -------------------------
# Anotaciones de tipo (no obligatorias)
# -------------------------
def sum_two_values(first_number: int, second_number: int):
    print(first_number + second_number)

sum_two_values("5", "7")  # sigue funcionando porque Python no obliga el tipo


# -------------------------
# Función con return
# -------------------------
def sum_two_values_with_return(first_value, second_value):
    return first_value + second_value

result = sum_two_values_with_return(10, 5)
print(result)


# -------------------------
# Función con f-string
# -------------------------
def print_name(name, surname):
    print(f"{name} {surname}")

print_name("Lopez", "Geral")

# Argumentos con nombre
print_name(surname="Lopez", name="Geral")


# -------------------------
# Parámetro con valor por defecto
# -------------------------
def print_name_with_default(name, surname, alias="Sin alias"):
    print(f"{name} {surname} {alias}")

print_name_with_default("Geral", "Lopez")
print_name_with_default("Geral", "Lopez", "ProfeGeralV")


# -------------------------
# Parámetros variables (*args)
# -------------------------
def print_upper_texts(*texts):
    for text in texts:
        print(text.upper())

print_upper_texts("Hola", "Python", "Profegeralv")
print_upper_texts("Hola")