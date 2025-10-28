class HorasAMinutos:
    def convertir_a_minutos(self, horas):
        return horas * 60

    def menu_horas():
        resultado = None
        instancia = HorasAMinutos()

        while True:
            print("\n== MENÚ: CONVERTIR HORAS A MINUTOS ==")
            print("1. Calcular conversión")
            print("2. Mostrar último resultado")
            print("3. Salir")

            try:
                opcion = int(input("Seleccione una opción: "))

                if opcion == 1:
                    horas = float(input("Ingrese la cantidad de horas: "))
                    resultado = instancia.convertir_a_minutos(horas)
                    print(f"{horas} horas equivalen a {resultado} minutos.")

                elif opcion == 2:
                    if resultado is not None:
                        print(f"Última conversión guardada: {resultado} minutos.")
                    else:
                        print("Aún no se ha realizado ninguna conversión.")

                elif opcion == 3:
                    print(" Saliendo del programa de conversión...")
                    break

                else:
                    print(" Opción no válida.")

            except ValueError:
                print("Ingrese solo números válidos.")


def ejecutar_horas():
    HorasAMinutos.menu_horas()
ejecutar_horas()
