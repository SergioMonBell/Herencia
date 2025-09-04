import math

class Figura:
    def calcular_area(self):
        raise NotImplementedError("Este metodo debe ser implementado en la subclase")

    def calcular_perimetro(self):
        raise NotImplementedError("Este metodo debe ser implementado en la subclase")


class Circulo(Figura):
    def __init__(self):
        self.__radio = float(input("Ingrese el radio del circulo: "))

    def get_radio(self):
        return self.__radio

    def set_radio(self, valor):
        self.__radio = valor

    def calcular_area(self):
        return math.pi * (self.__radio ** 2)

    def calcular_perimetro(self):
        return 2 * math.pi * self.__radio


class Rectangulo(Figura):
    def __init__(self):
        self.__base = float(input("Ingrese la base del rectangulo: "))
        self.__altura = float(input("Ingrese la altura del rectangulo: "))

    def get_base(self):
        return self.__base

    def set_base(self, valor):
        self.__base = valor

    def get_altura(self):
        return self.__altura

    def set_altura(self, valor):
        self.__altura = valor

    def calcular_area(self):
        return self.__base * self.__altura

    def calcular_perimetro(self):
        return 2 * (self.__base + self.__altura)


class Triangulo(Figura):
    def __init__(self):
        self.__base = float(input("Ingrese la base del triangulo: "))
        self.__altura = float(input("Ingrese la altura del triangulo: "))
        self.__lado_a = float(input("Ingrese el lado A del triangulo: "))
        self.__lado_b = float(input("Ingrese el lado B del triangulo: "))

    def get_base(self):
        return self.__base

    def set_base(self, valor):
        self.__base = valor

    def get_altura(self):
        return self.__altura

    def set_altura(self, valor):
        self.__altura = valor

    def get_lado_a(self):
        return self.__lado_a

    def set_lado_a(self, valor):
        self.__lado_a = valor

    def get_lado_b(self):
        return self.__lado_b

    def set_lado_b(self, valor):
        self.__lado_b = valor

    def calcular_area(self):
        return (self.__base * self.__altura) / 2

    def calcular_perimetro(self):
        lado_c = math.sqrt((self.__base ** 2) + (self.__altura ** 2))
        return self.__lado_a + self.__lado_b + lado_c


# Ejecución del programa
if __name__ == "__main__":
    # Circulo
    circulo = Circulo()
    print(f"Área círculo: {circulo.calcular_area()}")
    print(f"Perímetro círculo: {circulo.calcular_perimetro()}")

    # Rectangulo
    rectangulo = Rectangulo()
    print(f"Área rectángulo: {rectangulo.calcular_area()}")
    print(f"Perímetro rectángulo: {rectangulo.calcular_perimetro()}")

    # Triangulo
    triangulo = Triangulo()
    print(f"Área triángulo: {triangulo.calcular_area()}")
    print(f"Perímetro triángulo: {triangulo.calcular_perimetro()}")