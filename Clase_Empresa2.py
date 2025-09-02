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

    def info_departamento(self):
        return "Recursos Humanos"


class Pais:
    def __init__(self, pais):
        self._pais = pais

    @property
    def pais(self):
        return self._pais

    @pais.setter
    def pais(self, valor):
        self._pais = valor

    def info_pais(self):
        return self.pais


class RrhhPeru(Rrhh, Pais):
    def __init__(self, codigo, nombre, apellido, salario, pais):
        Rrhh.__init__(self, codigo, nombre, apellido, salario)
        Pais.__init__(self, pais)

    def imprimir_presentacion(self):
        print(f"Hola, mi nombre es {self.nombre} y mi código es {self.codigo}.")
        print(f"Trabajo en {self.info_departamento()}.")
        print(f"Vivo en {self.info_pais()}.")

codigo = int(input("Ingrese el código: "))
nombre = input("Ingrese el nombre: ")
apellido = input("Ingrese el apellido: ")
salario = float(input("Ingrese el salario: "))
pais = input("Ingrese el país: ")

colaborador = RrhhPeru(codigo, nombre, apellido, salario, pais)
colaborador.imprimir_presentacion()

aumento = float(input("Ingrese el monto de aumento: "))
colaborador.aumentar_salario(aumento)
colaborador.imprimir_pantalla()