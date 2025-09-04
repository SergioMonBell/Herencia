class Padre:
    def __init__(self):
        self.__nombre_padre = input("Ingrese el nombre del padre: ")

    def get_nombre_padre(self):
        return self.__nombre_padre

    def set_nombre_padre(self, valor):
        self.__nombre_padre = valor

    def manejar(self):
        print("El padre maneja su carro para llevar a su hijo al colegio.")

    def pintar(self):
        print("El padre pinta la fachada de su casa.")


class Madre:
    def __init__(self):
        self.__nombre_madre = input("Ingrese el nombre de la madre: ")

    def get_nombre_madre(self):
        return self.__nombre_madre

    def set_nombre_madre(self, valor):
        self.__nombre_madre = valor

    def cocinar(self):
        print("La madre cocina el desayuno y almuerzo para sus hijos.")

    def bailar(self):
        print("La madre baila todos los ritmos.")


class Hija(Padre, Madre):
    def __init__(self):
        Padre.__init__(self)
        Madre.__init__(self)
        self.__nombre_hija = input("Ingrese el nombre de la hija: ")

    def get_nombre_hija(self):
        return self.__nombre_hija

    def set_nombre_hija(self, valor):
        self.__nombre_hija = valor

    def amor(self):
        print("Amo a mis padres.")


# Ejemplo de uso
if __name__ == "__main__":
    hija = Hija()
    hija.manejar()
    hija.pintar()
    hija.cocinar()
    hija.bailar()
    hija.amor()
