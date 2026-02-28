# =========================
# CLASES EN PYTHON
# =========================

# -------------------------
# Clase vacía
# -------------------------
class MyEmptyPerson:
    pass

print(MyEmptyPerson)      # muestra el molde
print(MyEmptyPerson())    # crea un objeto


# -------------------------
# Clase con constructor
# -------------------------
class Person:

    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

my_person = Person("biel", "ramos")
print(f"{my_person.name} {my_person.surname}")


# -------------------------
# Clase con método
# -------------------------
class Person:

    def __init__(self, name, surname):
        self.full_name = f"{name} {surname}"

    def walk(self):
        print(f"{self.full_name} está caminando")

my_person = Person("Geral", "Lopez")
print(my_person.full_name)
my_person.walk()


# -------------------------
# Modificar atributo después de crear objeto
# -------------------------
my_person.full_name = "messiiiiii)"
print(my_person.full_name)