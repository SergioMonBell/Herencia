class Colaborador:
    def __init__(self, codigo, nombre, apellido, salario):
        self.codigo = codigo
        self.nombre = nombre
        self.apellido = apellido
        self.salario = salario

    def imprimir_pantalla(self):
        print("=" * 26)
        print(f"Codigo: {self.codigo}")
        print(f"Nombre: {self.nombre}")
        print(f"Apellido: {self.apellido}")
        print(f"Salario: {self.salario}")


class Rrhh(Colaborador):
    def aumentar_salario(self, cantidad):
        self.salario += cantidad


# Ejecución según el ejemplo
juan = Rrhh(1, 'Juan', 'Salas', 10000)
juan.imprimir_pantalla()
juan.aumentar_salario(1000)
juan.imprimir_pantalla()
