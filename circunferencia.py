import math

class CircunferenciaCirculo:
    def calcular_circunferencia(self, radio):
       
        return 2 * math.pi * radio
    def menu_circunferencia():
        resultado = None
        instancia = CircunferenciaCirculo()

        while True:
            print("\n== MENÚ: CIRCUNFERENCIA DE UN CÍRCULO ==")
            print("1. Calcular circunferencia")
            print("2. Mostrar último resultado")
            print("3. Salir")

            try:
                opcion = int(input("Seleccione una opción: "))

                if opcion == 1:
                    radio = float(input("Ingrese el radio del círculo: "))
                    resultado = instancia.calcular_circunferencia(radio)
                    print(f" La circunferencia del círculo es: {resultado:.2f}")

                elif opcion == 2:
                    if resultado is not None:
                        print(f"Último resultado guardado: {resultado:.2f}")
                    else:
                        print("Aún no se ha realizado ningún cálculo.")

                elif opcion == 3:
                    print("Saliendo del programa de circunferencia...")
                    break

                else:
                    print(" Opción no válida.")

            except ValueError:
                print(" Ingrese solo números válidos.")


def ejecutar_circunferencia():
    CircunferenciaCirculo.menu_circunferencia()
    ejecutar_circunferencia()
