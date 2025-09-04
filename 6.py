# Superclase principal
class Animales:
    def __init__(self, nombre):
        self.nombre = nombre

    def tipo(self):
        print(f"{self.nombre} es un animal.")

# Clase intermedia: Mamíferos hereda de Animales
class Mamiferos(Animales):
    def __init__(self, nombre):
        super().__init__(nombre)  # Llama al constructor de Animales

    def caracteristica(self):
        print(f"{self.nombre} es un mamífero.")

# Clases que representan habilidades que NO tiene el animal
class No_nada:
    def nadar(self):
        print("No sabe nadar.")

class No_vuela:
    def volar(self):
        print("No sabe volar.")

# Clase Perro que hereda de No_nada y No_vuela (biparental)
class Perro(No_nada, No_vuela, Mamiferos):
    def __init__(self, nombre):
        super().__init__(nombre)  # Llama a Mamiferos y luego a Animales

    def sonido(self):
        print(f"{self.nombre} dice: ¡Guau!")

# Uso del programa
mi_perro = Perro("Puchis")
mi_perro.tipo()           # Método de Animales
mi_perro.caracteristica() # Método de Mamíferos
mi_perro.sonido()         # Método de Perro
mi_perro.nadar()          # Método de No_nada
mi_perro.volar()          # Método de No_vuela