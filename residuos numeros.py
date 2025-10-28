class ResiduoDivision:
    def calcular_residuo(self, num1, num2):
       
            return num1 % num2

    def menu_residuo():
        
        resultado = None
        instancia = ResiduoDivision()

        while True:
            print("\n== MENÚ: RESIDUO DE UNA DIVISIÓN ==")
            print("1. Calcular residuo")
            print("2. Mostrar último resultado")
            print("3. Salir")

            try:
                opcion = int(input("Seleccione una opción: "))

                if opcion == 1:
                    num1 = float(input("Ingrese el primer número (dividendo): "))
                    num2 = float(input("Ingrese el segundo número (divisor): "))

                    resultado = instancia.calcular_residuo(num1, num2)

                    if resultado is None:
                        print(" No se puede dividir entre cero.")
                    else:
                        print(f" El residuo de {num1} ÷ {num2} es: {resultado}")

                elif opcion == 2:
                    if resultado is not None:
                        print(f"Último resultado guardado: {resultado}")
                    else:
                        print("No hay resultados aún.")

                elif opcion == 3:
                    print(" Saliendo del programa de residuo...")
                    break

                else:
                    print(" Opción no válida.")
            except ValueError:
                print("Ingrese solo números válidos.")


def ejecutar_residuo():
    ResiduoDivision.menu_residuo()
ejecutar_residuo()