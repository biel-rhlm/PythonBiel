# Bucle for recorriendo colecciones
my_list = [35, 24, 62, 52, 30, 30, 17]
for element in my_list:
    print(element)

my_set = {"biel", "ramos", 35}
for element in my_set:
    print(element)

my_tuple = (35, 1.77, "Biel", "Ramos", "Rifà")
for element in my_tuple:
    print(element)

my_dict = {"Nombre": "geral", "Apellido": "lopez", "Edad": 35, 1: "Python"}
print("Claves del diccionario:")
for element in my_dict:
    print(element)

print("Valores del diccionario:")
for value in my_dict.values():
    print(value)

print("Claves y valores del diccionario:")
for key, value in my_dict.items():
    print(key, ":", value)
