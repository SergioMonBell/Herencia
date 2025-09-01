#Actividad1
class Padre:
    def __init__(self):
        self.atributo1 = 8
        print("Inicialización de la clase padre")

    def metodoPadre(self):
        print("Ejecución del método de la clase padre")
#Actividad2
class Hija(Padre):
    def metodoHija(self):
        print("Ejecución del método de la clase hija")

#Actividad3
class Padre:
    def __init__(self):
        self.atributo1 = 8
        print("Inicialización de la clase padre")

    def metodoPadre(self):
        print("Ejecución del método de la clase padre")


class Hija(Padre):
    def metodoHija(self):
        print("Ejecución del método de la clase hija")

hija = Hija()

hija.metodoPadre()