class AreaTriangulo:
    def calcular_area(self, base, altura):
        
        return (base * altura) / 2

    def menu_area():
   
        resultado = None
        instancia = AreaTriangulo()

        while True:
            print("\n== MENÚ: ÁREA DE UN TRIÁNGULO ==")
            print("1. Calcular área")
            print("2. Mostrar último resultado")
            print("3. Salir")

            try:
                opcion = int(input("Seleccione una opción: "))

                if opcion == 1:
                    base = float(input("Ingrese la base del triángulo: "))
                    altura = float(input("Ingrese la altura del triángulo: "))
                    resultado = instancia.calcular_area(base, altura)
                    print(f" El área del triángulo es: {resultado}")

                elif opcion == 2:
                    if resultado is not None:
                        print(f"Último resultado guardado: {resultado}")
                    else:
                        print("Aún no se ha realizado ningún cálculo.")

                elif opcion == 3:
                    print("Saliendo del programa de área...")
                    break

                else:
                    print("Opción no válida.")
            except ValueError:
                print("Ingrese solo números válidos.")


def ejecutar_area():
    AreaTriangulo.menu_area()
ejecutar_area()