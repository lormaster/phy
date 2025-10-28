class ejercicio6:
    def calcular_volumen_cono(self, radio, altura):
        import math
        return (1/3) * math.pi * (radio ** 2) * altura
    def main_cono():
        volumen = None  
        instancia = ejercicio6()
        while True:
            print("\n == menu para calcular el volumen de un cono == ")
            print("1. Calcular volumen de un cono")
            print("2. mostrar resultado")
            print("3. salir")
            opcion = input("Seleccione una opción: ")
            if opcion == "1":
                radio = float(input("Ingrese el radio de la base del cono: "))
                altura = float(input("Ingrese la altura del cono: "))
                volumen = instancia.calcular_volumen_cono(radio, altura)
            elif opcion == "2":
                if volumen is not None:
                    print(f"El volumen del cono es: {volumen}")
                else:
                    print("Primero debe calcular el volumen.")
            elif opcion == "3":
                print("Saliendo del programa.")
                break
            else:
                print("Opción no válida. Por favor, intente de nuevo.")
def ejecutar():
    ejercicio6.main_cono()
ejecutar()