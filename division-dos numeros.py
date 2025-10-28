class DivisionNumeros:
    # === FUNCIÓN DE PROCESAMIENTO ===
    def calcular_division(self, num1, num2):
            return num1 / num2

    # === FUNCIÓN PRINCIPAL ===
    def menu_division():
        
        resultado = None
        instancia = DivisionNumeros()

        while True:
            print("\n== MENÚ: DIVISIÓN DE DOS NÚMEROS ==")
            print("1. Calcular división")
            print("2. Mostrar último resultado")
            print("3. Salir")

            try:
                opcion = int(input("Ingrese una opción: "))

                if opcion == 1:
                    # === ENTRADA ===
                    num1 = float(input("Ingrese el primer número (dividendo): "))
                    num2 = float(input("Ingrese el segundo número (divisor): "))

                    # === PROCESAMIENTO ===
                    resultado = instancia.calcular_division(num1, num2)

                elif opcion == 2:
                    # Mostrar resultado anterior
                    if resultado is not None:
                        print(f"Último resultado guardado: {resultado}")
                    else:
                        print("Aún no se ha realizado ningún cálculo.")

                elif opcion == 3:
                    print(" Saliendo del programa de división...")
                    break

                else:
                    print(" Opción no válida. Intente nuevamente.")

            except ValueError:
                print("Error: Debe ingresar un número válido.")


# === FUNCIÓN DE EJECUCIÓN ===
def ejecutar_division():
    DivisionNumeros.menu_division()
ejecutar_division()

# === LLAMADA PRINCIPAL ===
# ejecutar_division()  # ← Descomenta esta línea para ejecutar el programa
