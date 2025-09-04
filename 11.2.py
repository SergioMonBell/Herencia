class Cliente:
    def __init__(self, dni, apellidos, nombres, fecha_nacimiento, saldo=0.0):
        self.__dni = dni
        self.__apellidos = apellidos
        self.__nombres = nombres
        self.__fecha_nacimiento = fecha_nacimiento
        self.__saldo = saldo

    # Getters
    def get_dni(self):
        return self.__dni

    def get_saldo(self):
        return self.__saldo

    # Setters
    def set_saldo(self, valor):
        if valor >= 0:
            self.__saldo = valor
        else:
            raise ValueError("El saldo no puede ser negativo.")

    def depositar(self, monto):
        if monto < 1 or monto > 10000:
            raise ValueError("El deposito debe estar entre 1 y 10000.")
        self.__saldo += monto

    def mostrar_datos(self):
        print(f"DNI: {self.__dni}")
        print(f"Apellidos: {self.__apellidos}")
        print(f"Nombres: {self.__nombres}")
        print(f"Saldo actual: {self.__saldo}")


# Ejecución
if __name__ == "__main__":
    # Simulamos que ya existe un cliente
    cliente = Cliente("12345678", "Perez Gomez", "Juan Carlos", "01/01/1990", 0.0)

    dni_ingresado = input("Ingrese su DNI: ")
    if dni_ingresado == cliente.get_dni():
        while True:
            try:
                monto = float(input("Ingrese monto a depositar: "))
                cliente.depositar(monto)
                cliente.mostrar_datos()
            except ValueError as e:
                print(f"Error: {e}")
            continuar = input("Desea realizar otro deposito? (s/n): ").lower()
            if continuar != "s":
                break
    else:
        print("El cliente no existe.")
