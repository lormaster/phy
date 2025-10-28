class Ejercicio:
    def es_multiplo(self, n1, n2):
        return n1 % n2 == 0

    @staticmethod
    def main_multiplo():
        resultado = None
        while True:
            print("\n == Menú: Verificar múltiplos ==")
            print("1. Comprobar si un número es múltiplo de otro")
            print("2. Mostrar resultado")
            print("3. Salir")
            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                n1 = int(input("Ingrese el primer número: "))
                n2 = int(input("Ingrese el segundo número: "))
                resultado = Ejercicio().es_multiplo(n1, n2)
                print("Verificación realizada correctamente.")
            
            elif opcion == "2":
                if resultado is not None:
                    if resultado:
                        print("El primer número es múltiplo del segundo.")
                    else:
                        print("El primer número NO es múltiplo del segundo.")
                else:
                    print("Primero debe realizar la verificación.")
            
            elif opcion == "3":
                print("Saliendo del programa.")
                break
            
            else:
                print("Opción no válida.")

def ejecutar():
    Ejercicio.main_multiplo()

# Llamada para ejecutar el programa
ejecutar()