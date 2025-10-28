class ParImpar:
    def determinar_paridad(self, numero):
       
        if numero % 2 == 0:
            return "par"
        else:
            return "impar"

    def menu_paridad():
        
        resultado = None
        instancia = ParImpar()

        while True:
            print("\n== MENÚ: PAR O IMPAR ==")
            print("1. Determinar si un número es par o impar")
            print("2. Mostrar último resultado")
            print("3. Salir")

            try:
                opcion = int(input("Seleccione una opción: "))

                if opcion == 1:
                    numero = int(input("Ingrese un número entero: "))
                    resultado = instancia.determinar_paridad(numero)
                    print(f" El número {numero} es {resultado.upper()}.")

                elif opcion == 2:
                    if resultado is not None:
                        print(f"Último resultado guardado: {resultado}")
                    else:
                        print("Aún no se ha realizado ningún cálculo.")

                elif opcion == 3:
                    print(" Saliendo del programa de par o impar...")
                    break

                else:
                    print(" Opción no válida.")
            except ValueError:
                print("Ingrese solo números válidos.")


def ejecutar_paridad():
    ParImpar.menu_paridad()
ejecutar_paridad()
