class Colaborador:
    def __init__(self, codigo, nombre, apellido, salario):
        self._codigo = codigo
        self._nombre = nombre
        self._apellido = apellido
        self._salario = salario

    @property
    def codigo(self):
        return self._codigo

    @codigo.setter
    def codigo(self, valor):
        self._codigo = valor

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        self._nombre = valor

    @property
    def apellido(self):
        return self._apellido

    @apellido.setter
    def apellido(self, valor):
        self._apellido = valor

    @property
    def salario(self):
        return self._salario

    @salario.setter
    def salario(self, valor):
        if valor < 0:
            print("El salario no puede ser negativo.")
        else:
            self._salario = valor

    def imprimir_pantalla(self):
        print("=" * 26)
        print(f"Codigo: {self.codigo}")
        print(f"Nombre: {self.nombre}")
        print(f"Apellido: {self.apellido}")
        print(f"Salario: {self.salario}")


class Rrhh(Colaborador):
    def aumentar_salario(self, cantidad):
        self.salario = self.salario + cantidad


codigo = int(input("Ingrese el código: "))
nombre = input("Ingrese el nombre: ")
apellido = input("Ingrese el apellido: ")
salario = float(input("Ingrese el salario: "))

colaborador = Rrhh(codigo, nombre, apellido, salario)
colaborador.imprimir_pantalla()

aumento = float(input("Ingrese el monto de aumento: "))
colaborador.aumentar_salario(aumento)
colaborador.imprimir_pantalla()
