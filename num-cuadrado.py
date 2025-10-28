class CuadradoNumero:
    # === FUNCIÓN DE PROCESAMIENTO ===
    def calcular_cuadrado(self, numero):
       
        return numero * numero

    # === FUNCIÓN PRINCIPAL ===
    def menu_cuadrado():
      
        resultado = None
        instancia = CuadradoNumero()

        while True:
            print("\n== MENÚ: CÁLCULO DEL CUADRADO DE UN NÚMERO ==")
            print("1. Calcular cuadrado")
            print("2. Mostrar último resultado")
            print("3. Salir")

            opcion = int(input("Ingrese una opción: "))

            if opcion == 1:
                # === ENTRADA ===
                numero = float(input("Ingrese un número: "))

                # === PROCESAMIENTO ===
                resultado = instancia.calcular_cuadrado(numero)
               

            elif opcion == 2:
                if resultado is not None:
                    print(f"Último cuadrado calculado: {resultado}")
                else:
                    print("Aún no se ha realizado ningún cálculo.")

            elif opcion == 3:
                print("Saliendo del programa del cuadrado...")
                break
            else:
                print("Opción no válida, intente de nuevo.")


# === FUNCIÓN DE EJECUCIÓN ===
def ejecutar_cuadrado():
    CuadradoNumero.menu_cuadrado()
ejecutar_cuadrado()