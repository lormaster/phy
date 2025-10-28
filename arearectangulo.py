class AreaRectangulo:
    def calcular_area(self, longitud, ancho):
       
        return longitud * ancho

    def menu_area_rectangulo():
        
        resultado = None
        instancia = AreaRectangulo()

        while True:
            print("\n== MENÚ: ÁREA DE UN RECTÁNGULO ==")
            print("1. Calcular área")
            print("2. Mostrar último resultado")
            print("3. Salir")

            try:
                opcion = int(input("Seleccione una opción: "))

                if opcion == 1:
                    longitud = float(input("Ingrese la longitud del rectángulo: "))
                    ancho = float(input("Ingrese el ancho del rectángulo: "))
                    resultado = instancia.calcular_area(longitud, ancho)
                    print(f" El área del rectángulo es: {resultado}")

                elif opcion == 2:
                    if resultado is not None:
                        print(f"Último resultado guardado: {resultado}")
                    else:
                        print("Aún no se ha realizado ningún cálculo.")

                elif opcion == 3:
                    print("Saliendo del programa de área...")
                    break

                else:
                    print(" Opción no válida.")

            except ValueError:
                print(" Ingrese solo números válidos.")


def ejecutar_rectangulo():
    AreaRectangulo.menu_area_rectangulo()
