class convertir_dolares_a_euros:
    def calcular(self, dolares):
        tasa_cambio = 0.85  # Ejemplo de tasa de cambio
        euros = dolares * tasa_cambio
        return euros
    def main_cambio():
        euros=None
        instancia = convertir_dolares_a_euros()
        while True:
            print("\n == menu para convertir dolares a euros ==     ")
            print("1. Convertir dolares a euros")
            print("2. mostrar el resultado de la conversion")
            print("3. mostrar como lo calcula")
            print("4. salir")
            opcion = input("Seleccione una opcion: ")
            if opcion == "1":
                dolares = float(input("Ingrese la cantidad en dolares: "))
                euros = instancia.calcular(dolares)
                print(f"{dolares} dolares han sido convertidos a euros.")
            elif opcion == "2":
                if euros is not None:
                    print(f"El resultado de la conversion es: {euros} euros")
                else:
                    print("Primero debe realizar una conversion.")
            elif opcion == "3":
                print("La conversion se realiza multiplicando la cantidad en dolares por la tasa de cambio (0.85).")
            elif opcion == "4":
                print("Saliendo del programa.")
                break
            else:
                print("Opcion no valida. Por favor intente de nuevo.")
def ejecutar():
    convertir_dolares_a_euros.main_cambio()
ejecutar()  