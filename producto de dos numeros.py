class ProductoNumeros:
    # === FUNCIÓN DE PROCESAMIENTO ===
    def calcular_producto(self, num1, num2):
       
    
        return num1 * num2

    # === FUNCIÓN PRINCIPAL ===
    def menu_producto():
        1
        resultado = None
        instancia = ProductoNumeros()

        while True:
            print("\n== MENÚ: PRODUCTO DE DOS NÚMEROS ==")
            print("1. Calcular producto")
            print("2. Mostrar último resultado")
            print("3. Salir")

            opcion = int(input("Ingrese una opción: "))

            if opcion == 1:
                # === ENTRADA ===
                num1 = float(input("Ingrese el primer número: "))
                num2 = float(input("Ingrese el segundo número: "))

                # === PROCESAMIENTO ===
                resultado = instancia.calcular_producto(num1, num2)

                # === SALIDA ===
                print(f"El producto de {num1} y {num2} es: {resultado}")

            elif opcion == 2:
                if resultado is not None:
                    print(f"Último resultado guardado: {resultado}")
                else:
                    print("Aún no se ha realizado ningún cálculo.")

            elif opcion == 3:
                print("Saliendo del programa de producto...")
                break
            else:
                print("Opción no válida, intente de nuevo.")


# === FUNCIÓN DE EJECUCIÓN ===
def ejecutar_producto():
    ProductoNumeros.menu_producto()
ejecutar_producto()