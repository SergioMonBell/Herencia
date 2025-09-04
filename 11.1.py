import re

class Cliente:
    def __init__(self):
        self.__dni = None
        self.__apellidos = None
        self.__nombres = None
        self.__fecha_nacimiento = None

    # Getters
    def get_dni(self):
        return self.__dni

    def get_apellidos(self):
        return self.__apellidos

    def get_nombres(self):
        return self.__nombres

    def get_fecha_nacimiento(self):
        return self.__fecha_nacimiento

    # Setters con validaciones
    def set_dni(self, valor):
        if valor.isdigit() and len(valor) == 8:
            self.__dni = valor
        else:
            raise ValueError("El DNI debe tener solo numeros y tener 8 digitos.")

    def set_apellidos(self, valor):
        if valor.strip() and all(palabra[0].isupper() for palabra in valor.split()):
            self.__apellidos = valor
        else:
            raise ValueError("Los apellidos deben iniciar con mayuscula y no pueden estar vacios.")

    def set_nombres(self, valor):
        if valor.strip() and all(palabra[0].isupper() for palabra in valor.split()):
            self.__nombres = valor
        else:
            raise ValueError("Los nombres deben iniciar con mayuscula y no pueden estar vacios.")

    def set_fecha_nacimiento(self, valor):
        if re.match(r"^\d{2}/\d{2}/\d{4}$", valor.strip()):
            self.__fecha_nacimiento = valor
        else:
            raise ValueError("Formato de fecha invalido. Use dd/mm/yyyy.")

    def mostrar_datos(self):
        print(f"DNI: {self.__dni}")
        print(f"Apellidos: {self.__apellidos}")
        print(f"Nombres: {self.__nombres}")
        print(f"Fecha de nacimiento: {self.__fecha_nacimiento}")


# Ejecución
if __name__ == "__main__":
    cliente = Cliente()
    try:
        cliente.set_dni(input("Ingrese DNI: "))
        cliente.set_apellidos(input("Ingrese Apellidos: "))
        cliente.set_nombres(input("Ingrese Nombres: "))
        cliente.set_fecha_nacimiento(input("Ingrese Fecha de nacimiento (dd/mm/yyyy): "))
        print("\nCliente registrado con exito:")
        cliente.mostrar_datos()
    except ValueError as e:
        print(f"Error: {e}")
