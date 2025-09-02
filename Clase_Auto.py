class Vehiculo:
    def __init__(self, marca, modelo, color, ruedas, cilindrada):
        self._marca = marca
        self._modelo = modelo
        self._color = color
        self._ruedas = ruedas
        self._cilindrada = cilindrada
        self._arranca = False
        self._acelera = False
        self._frena = False

    # Getters
    def get_marca(self):
        return self._marca

    def get_modelo(self):
        return self._modelo

    def get_color(self):
        return self._color

    def get_ruedas(self):
        return self._ruedas

    def get_cilindrada(self):
        return self._cilindrada

    def get_arranca(self):
        return self._arranca

    def get_acelera(self):
        return self._acelera

    def get_frena(self):
        return self._frena

    # Setters
    def set_marca(self, marca):
        self._marca = marca

    def set_modelo(self, modelo):
        self._modelo = modelo

    def set_color(self, color):
        self._color = color

    def set_ruedas(self, ruedas):
        self._ruedas = ruedas

    def set_cilindrada(self, cilindrada):
        self._cilindrada = cilindrada

    def arrancar(self, estado: bool):
        self._arranca = estado

    def acelerar(self, estado: bool):
        self._acelera = estado

    def frenar(self, estado: bool):
        self._frena = estado

    def mostrar_info(self):
        print(f"Marca: {self.get_marca()}")
        print(f"Modelo: {self.get_modelo()}")
        print(f"Color: {self.get_color()}")
        print(f"Ruedas: {self.get_ruedas()}")
        print(f"Cilindrada: {self.get_cilindrada()}")
        print(f"Arranca: {self.get_arranca()}")
        print(f"Acelera: {self.get_acelera()}")
        print(f"Frena: {self.get_frena()}")


class Bicicleta(Vehiculo):
    pass


class Furgoneta(Vehiculo):
    pass


marca = input("Ingrese la marca: ")
modelo = input("Ingrese el modelo: ")
color = input("Ingrese el color: ")
ruedas = int(input("Ingrese el número de ruedas: "))
cilindrada = int(input("Ingrese la cilindrada: "))

mi_bicicleta = Bicicleta(marca, modelo, color, ruedas, cilindrada)

mi_bicicleta.arrancar(True)
mi_bicicleta.acelerar(True)
mi_bicicleta.frenar(False)

mi_bicicleta.mostrar_info()

