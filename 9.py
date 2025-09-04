class Persona:
    def __init__(self):
        self.__identificacion = input("Ingrese la identificacion: ")
        self.__nombre = input("Ingrese el nombre: ")
        self.__apellido = input("Ingrese el apellido: ")

    # Getters
    def get_identificacion(self):
        return self.__identificacion

    def get_nombre(self):
        return self.__nombre

    def get_apellido(self):
        return self.__apellido

    # Setters
    def set_identificacion(self, valor):
        self.__identificacion = valor

    def set_nombre(self, valor):
        self.__nombre = valor

    def set_apellido(self, valor):
        self.__apellido = valor

    def mostrar_datos(self):
        print("==========================")
        print(f"Nombre: {self.__nombre}")
        print(f"Apellido: {self.__apellido}")


class Cliente(Persona):
    def __init__(self):
        super().__init__()
        self.__direccion_fiscal = input("Ingrese la direccion fiscal: ")
        self.__codigo_postal = input("Ingrese el codigo postal: ")
        self.__estado = input("Ingrese el estado: ")

    # Getters
    def get_direccion_fiscal(self):
        return self.__direccion_fiscal

    def get_codigo_postal(self):
        return self.__codigo_postal

    def get_estado(self):
        return self.__estado

    # Setters
    def set_direccion_fiscal(self, valor):
        self.__direccion_fiscal = valor

    def set_codigo_postal(self, valor):
        self.__codigo_postal = valor

    def set_estado(self, valor):
        self.__estado = valor

    def mostrar_datos(self):
        print("==========================")
        print(f"Nombre: {self.get_nombre()}")
        print(f"Apellido: {self.get_apellido()}")
        print(f"Direccion: {self.__direccion_fiscal}")
        print(f"Postal: {self.__codigo_postal}")
        print(f"Estado: {self.__estado}")


# Ejemplo de uso
if __name__ == "__main__":
    print("=== Persona ===")
    persona1 = Persona()
    persona1.mostrar_datos()

    print("=== Cliente ===")
    cliente1 = Cliente()
    cliente1.mostrar_datos()