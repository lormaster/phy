class RaizCuadrada:
    def calcular_raiz(self, numero):
       
            return numero ** 0.5

    def menu_raiz():
       
        resultado = None
        instancia = RaizCuadrada()

        while True:
            print("\n== MENÚ: RAÍZ CUADRADA ==")
            print("1. Calcular raíz cuadrada")
            print("2. Mostrar último resultado")
            print("3. Salir")

            try:
                opcion = int(input("Seleccione una opción: "))

                if opcion == 1:
                    numero = float(input("Ingrese un número: "))
                    resultado = instancia.calcular_raiz(numero)

                    if resultado is None:
                        print("No se puede calcular la raíz de un número negativo.")
                    else:
                        print(f" La raíz cuadrada de {numero} es: {resultado}")

                elif opcion == 2:
                    if resultado is not None:
                        print(f"Último resultado guardado: {resultado}")
                    else:
                        print("Aún no se ha realizado ningún cálculo.")

                elif opcion == 3:
                    print("Saliendo del programa de raíz cuadrada...")
                    break

                else:
                    print("Opción no válida.")
            except ValueError:
                print("Ingrese solo números válidos.")


def ejecutar_raiz():
    RaizCuadrada.menu_raiz()
ejecutar_raiz()
