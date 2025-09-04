class Calculadora_Basica:
    def __init__(self, numero1=0, numero2=0):
        self.__numero1 = numero1
        self.__numero2 = numero2

    # Getters
    def get_numero1(self):
        return self.__numero1

    def get_numero2(self):
        return self.__numero2

    # Setters
    def set_numero1(self, valor):
        self.__numero1 = valor

    def set_numero2(self, valor):
        self.__numero2 = valor

    # Métodos de operaciones
    def sumar(self):
        resultado = self.__numero1 + self.__numero2
        print(f"La suma de {self.__numero1} y {self.__numero2} es {resultado}")
        return resultado

    def restar(self):
        resultado = self.__numero1 - self.__numero2
        print(f"La resta de {self.__numero1} y {self.__numero2} es {resultado}")
        return resultado


class Calculadora_Avanzada:
    def __init__(self, base=0, exponente=0, radicando=0, indice=2):
        self.__base = base
        self.__exponente = exponente
        self.__radicando = radicando
        self.__indice = indice

    # Getters
    def get_base(self):
        return self.__base

    def get_exponente(self):
        return self.__exponente

    def get_radicando(self):
        return self.__radicando

    def get_indice(self):
        return self.__indice

    # Setters
    def set_base(self, valor):
        self.__base = valor

    def set_exponente(self, valor):
        self.__exponente = valor

    def set_radicando(self, valor):
        self.__radicando = valor

    def set_indice(self, valor):
        self.__indice = valor

    # Métodos de operaciones
    def potenciacion(self):
        resultado = self.__base ** self.__exponente
        return resultado

    def radicacion(self):
        if self.__indice == 0:
            raise ValueError("El indice de radicacion no puede ser cero.")
        resultado = self.__radicando ** (1 / self.__indice)
        return resultado


# Ejemplo de uso
if __name__ == "__main__":
    # Calculadora básica
    calc_basica = Calculadora_Basica()
    calc_basica.set_numero1(float(input("Ingrese el primer numero: ")))
    calc_basica.set_numero2(float(input("Ingrese el segundo numero: ")))
    calc_basica.sumar()
    calc_basica.restar()

    # Calculadora avanzada
    calc_avanzada = Calculadora_Avanzada()
    calc_avanzada.set_base(2)
    calc_avanzada.set_exponente(3)
    print(f"Potenciacion: {calc_avanzada.potenciacion()}")

    calc_avanzada.set_radicando(27)
    calc_avanzada.set_indice(3)
    print(f"Radicacion: {calc_avanzada.radicacion()}")
