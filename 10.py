class Pais:
    def __init__(self):
        self.__nombre = input("Ingrese el nombre del pais: ")
        self.__continente = input("Ingrese el continente: ")

    # Getters
    def get_nombre(self):
        return self.__nombre

    def get_continente(self):
        return self.__continente

    # Setters
    def set_nombre(self, valor):
        self.__nombre = valor

    def set_continente(self, valor):
        self.__continente = valor

    # Método imprimir
    def imprimir(self):
        print(f"Nombre: {self.__nombre}")
        print(f"Continente: {self.__continente}")


class Peru(Pais):
    def __init__(self):
        super().__init__()
        self.__capital = input("Ingrese la capital de Peru: ")
        self.__poblacion = input("Ingrese la poblacion de Peru: ")

    def get_capital(self):
        return self.__capital

    def get_poblacion(self):
        return self.__poblacion

    def set_capital(self, valor):
        self.__capital = valor

    def set_poblacion(self, valor):
        self.__poblacion = valor

    # Sobrescribir imprimir
    def imprimir(self):
        print(f"Nombre: {self.get_nombre()}")
        print(f"Continente: {self.get_continente()}")
        print(f"Capital: {self.__capital}")
        print(f"Poblacion: {self.__poblacion}")


class Argentina(Pais):
    def __init__(self):
        super().__init__()
        self.__capital = input("Ingrese la capital de Argentina: ")
        self.__poblacion = input("Ingrese la poblacion de Argentina: ")

    def get_capital(self):
        return self.__capital

    def get_poblacion(self):
        return self.__poblacion

    def set_capital(self, valor):
        self.__capital = valor

    def set_poblacion(self, valor):
        self.__poblacion = valor

    # Sobrescribir imprimir
    def imprimir(self):
        print(f"Nombre: {self.get_nombre()}")
        print(f"Continente: {self.get_continente()}")
        print(f"Capital: {self.__capital}")
        print(f"Poblacion: {self.__poblacion}")


# Ejemplo de uso
if __name__ == "__main__":
    print("=== Datos de Peru ===")
    peru = Peru()
    peru.imprimir()

    print("\n=== Datos de Argentina ===")
    argentina = Argentina()
    argentina.imprimir()
