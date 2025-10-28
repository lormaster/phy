class Ejercicio:
    def mayor_numero(self, n1, n2):
        return n1 if n1 > n2 else n2

    @staticmethod
    def main_mayor():
        resultado = None
        while True:
            print("\n == Menú: Mayor de dos números ==")
            print("1. Calcular mayor")
            print("2. Mostrar resultado")
            print("3. Salir")
            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                n1 = float(input("Ingrese el primer número: "))
                n2 = float(input("Ingrese el segundo número: "))
                resultado = Ejercicio().mayor_numero(n1, n2)
                print("Cálculo realizado correctamente.")
            
            elif opcion == "2":
                if resultado is not None:
                    print("El número mayor es:", resultado)
                else:
                    print("Primero debe calcular el mayor.")
            
            elif opcion == "3":
                print("Saliendo del programa.")
                break
            
            else:
                print("Opción no válida.")

def ejecutar():
    Ejercicio.main_mayor()

# Llamada para ejecutar el programa
ejecutar()