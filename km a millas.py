class KilometrosAMillas:
    def convertir_a_millas(self, kilometros):
       
        return kilometros * 0.621371

    def menu_km_millas():
        resultado = None
        instancia = KilometrosAMillas()

        while True:
            print("\n== MENÚ: CONVERTIR KILÓMETROS A MILLAS ==")
            print("1. Calcular conversión")
            print("2. Mostrar último resultado")
            print("3. Salir")

            try:
                opcion = int(input("Seleccione una opción: "))

                if opcion == 1:
                    kilometros = float(input("Ingrese la distancia en kilómetros: "))
                    resultado = instancia.convertir_a_millas(kilometros)
                    print(f"{kilometros} km equivalen a {resultado:.2f} millas.")

                elif opcion == 2:
                    if resultado is not None:
                        print(f"Última conversión guardada: {resultado:.2f} millas.")
                    else:
                        print("Aún no se ha realizado ninguna conversión.")

                elif opcion == 3:
                    print(" Saliendo del programa de conversión...")
                    break

                else:
                    print(" Opción no válida.")

            except ValueError:
                print(" Ingrese solo números válidos.")


def ejecutar_km_millas():
    KilometrosAMillas.menu_km_millas()
ejecutar_km_millas()
