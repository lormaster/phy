class Ejercicio:
    def calcular_5_por_ciento(self, valor):
        return valor * 0.05

    @staticmethod
    def main_5_por_ciento():
        resultado = None
        while True:
            print("\n == Menú: calcular el 5% de un valor ==")
            print("1. Calcular 5%")
            print("2. Mostrar resultado")
            print("3. Salir")
            opcion = input("Ingrese una opción: ")

            if opcion == "1":
                valor = float(input("Ingrese el valor: "))
                resultado = Ejercicio().calcular_5_por_ciento(valor)
                print("Cálculo del 5% realizado correctamente.")
            
            elif opcion == "2":
                if resultado is not None:
                    print("El 5% del valor es:", resultado)
                else:
                    print("Primero debe calcular el 5%.")
            
            elif opcion == "3":
                print("Saliendo del programa.")
                break
            
            else:
                print("Opción no válida, intente de nuevo.")

def ejecutar():
    Ejercicio.main_5_por_ciento()

# Llamada para ejecutar el programa
ejecutar()