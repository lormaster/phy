class Ejercicio:
    def calcular_cociente(self, n1, n2):
        return n1 // n2

    @staticmethod
    def main_cociente():
        resultado = None
        while True:
            print("\n == Menú de cociente de división entera ==")
            print("1. Calcular cociente")
            print("2. Mostrar resultado")
            print("3. Salir")
            opcion = input("Ingrese una opción: ")

            if opcion == "1":
                n1 = int(input("Ingrese el primer número entero: "))
                n2 = int(input("Ingrese el segundo número entero: "))
                resultado = Ejercicio().calcular_cociente(n1, n2)
                print("Cálculo realizado correctamente.")
            
            elif opcion == "2":
                if resultado is not None:
                    print("El cociente de la división entera es:", resultado)
                else:
                    print("Primero debe calcular el cociente.")
            
            elif opcion == "3":
                print("Saliendo del programa.")
                break
            
            else:
                print("Opción no válida, intente de nuevo.")

def ejecutar():
    Ejercicio.main_cociente()

# Llamada para ejecutar el programa
ejecutar()