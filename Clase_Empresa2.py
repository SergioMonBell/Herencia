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

    def info_departamento(self):
        return "Recursos Humanos"


class Pais:
    def __init__(self, pais):
        self.pais = pais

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


# Ejemplo de uso
juan = RrhhPeru(1, 'Juan', 'Salas', 10000, 'Perú')
juan.imprimir_presentacion()