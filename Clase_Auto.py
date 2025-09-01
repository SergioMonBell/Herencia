class Vehiculo:
    def __init__(self, marca, modelo, color, ruedas, cilindrada):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.ruedas = ruedas
        self.cilindrada = cilindrada
        self.arranca = False
        self.acelera = False
        self.frena = False

    def arrancar(self, estado: bool):
        self.arranca = estado

    def acelerar(self, estado: bool):
        self.acelera = estado

    def frenar(self, estado: bool):
        self.frena = estado

    def mostrar_info(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Color: {self.color}")
        print(f"Ruedas: {self.ruedas}")
        print(f"Cilindrada: {self.cilindrada}")
        print(f"Arranca: {self.arranca}")
        print(f"Acelera: {self.acelera}")
        print(f"Frena: {self.frena}")


class Bicicleta(Vehiculo):
    pass


class Furgoneta(Vehiculo):
    pass


# Crear un objeto Bicicleta con los datos del ejemplo
mi_bicicleta = Bicicleta("Scott", "Trek", "azul", 2, 0)

# Mostrar la información
mi_bicicleta.mostrar_info()
