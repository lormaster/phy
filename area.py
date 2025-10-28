class ejercicio:
    def calcular_area_triangulo(self, base, altura):
        return (base * altura) / 2

    @staticmethod
    def main_triangulo():
        area = None
        while True:
            print("\n== Menú del Triángulo ==")
            print("1. Calcular área del triángulo")
            print("2. Mostrar resultado")
            print("3. Salir")
            opcion = int(input("Ingrese una opción: "))

            if opcion == 1:
                base = float(input("Ingrese la base del triángulo: "))
                altura = float(input("Ingrese la altura del triángulo: "))
                area = ejercicio().calcular_area_triangulo(base, altura)
                print("Área calculada correctamente.")
            
            elif opcion == 2:
                if area is not None:
                    print("El área del triángulo es:", area)
                else:
                    print("Primero debe calcular el área.")
            
            elif opcion == 3:
                print("Saliendo del programa.")
                break
            
            else:
                print("Opción no válida, intente de nuevo.")

def ejecutar():
    ejercicio.main_triangulo()

# Llamar a la función principal
ejecutar()

    