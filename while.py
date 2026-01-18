# Uso de if después de un while
my_condition = 0

while my_condition < 10:
    print(my_condition)
    my_condition += 2

if my_condition == 10:
    print("Mi condición es igual a 10")
else:
    print("Mi condición es mayor o igual que 10")

print("La ejecución continúa")
