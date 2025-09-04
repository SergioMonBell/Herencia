class Vehiculo:
    def __init__(self):
        self.__marca = input("Ingrese la marca: ")
        self.__modelo = input("Ingrese el modelo: ")
        self.__color = input("Ingrese el color: ")
        self.__ruedas = int(input("Ingrese la cantidad de ruedas: "))
        self.__cilindrada = int(input("Ingrese la cilindrada: "))
        self.__arranca = False
        self.__acelera = False
        self.__frena = False

    # Getters
    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo

    def get_color(self):
        return self.__color

    def get_ruedas(self):
        return self.__ruedas

    def get_cilindrada(self):
        return self.__cilindrada

    def get_arranca(self):
        return self.__arranca

    def get_acelera(self):
        return self.__acelera

    def get_frena(self):
        return self.__frena

    # Setters
    def set_marca(self, valor):
        self.__marca = valor

    def set_modelo(self, valor):
        self.__modelo = valor

    def set_color(self, valor):
        self.__color = valor

    def set_ruedas(self, valor):
        self.__ruedas = valor

    def set_cilindrada(self, valor):
        self.__cilindrada = valor

    def set_arranca(self, valor):
        self.__arranca = valor

    def set_acelera(self, valor):
        self.__acelera = valor

    def set_frena(self, valor):
        self.__frena = valor

    # Métodos de acción
    def arrancar(self, estado):
        self.__arranca = bool(estado)

    def acelerar(self, estado):
        self.__acelera = bool(estado)

    def frenar(self, estado):
        self.__frena = bool(estado)

    # Mostrar información
    def mostrar_informacion(self):
        print(f"Marca: {self.__marca}")
        print(f"Modelo: {self.__modelo}")
        print(f"Color: {self.__color}")
        print(f"Ruedas: {self.__ruedas}")
        print(f"Cilindrada: {self.__cilindrada}")
        print(f"Arranca: {self.__arranca}")
        print(f"Acelera: {self.__acelera}")
        print(f"Frena: {self.__frena}")


class Bicicleta(Vehiculo):
    def __init__(self):
        super().__init__()


class Furgoneta(Vehiculo):
    def __init__(self):
        super().__init__()


# Ejemplo de uso
if __name__ == "__main__":
    print("=== Bicicleta ===")
    bici = Bicicleta()
    bici.mostrar_informacion()

    print("\n=== Furgoneta ===")
    furgoneta = Furgoneta()
    furgoneta.mostrar_informacion()

