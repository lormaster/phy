class Ejercicio:
    def calcular_descuento(self, precio, descuento):
        return precio - (precio * descuento / 100)

    @staticmethod
    def main_descuento():
        resultado = None
        while True:
            print("\n == Menú de cálculo de descuento ==")
            print("1. Calcular precio con descuento")
            print("2. Mostrar resultado")
            print("3. Salir")
            opcion = input("Ingrese una opción: ")

            if opcion == "1":
                precio = float(input("Ingrese el precio original: "))
                descuento = float(input("Ingrese el porcentaje de descuento: "))
                resultado = Ejercicio().calcular_descuento(precio, descuento)
                print("Descuento aplicado correctamente.")
            
            elif opcion == "2":
                if resultado is not None:
                    print("El precio final con descuento es:", resultado)
                else:
                    print("Primero debe calcular el descuento.")
            
            elif opcion == "3":
                print("Saliendo del programa.")
                break
            
            else:
                print("Opción no válida, intente de nuevo.")

def ejecutar():
    Ejercicio.main_descuento()

# Llamada para ejecutar el programa
ejecutar()