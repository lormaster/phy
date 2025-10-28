class ejercicio4:
    def calcular_volumen_cilindro(self, radio, altura):
        import math
        return math.pi * (radio ** 2) * altura
    def main_cilindro():
        volumen = None
        while True:
            try:
                print("\n == menu para sacar el volumen de un cilindro == \n")
                print("1. Calcular volumen")
                print("2. mostrar volumen")
                print("3. salir")
                opcion = int(input("ingrese una opcion: "))
                if opcion == 1:
                    radio = float(input("ingrese el radio del cilindro: "))
                    altura = float(input("ingrese la altura del cilindro: "))
                    volumen = ejercicio4().calcular_volumen_cilindro(radio, altura)
                elif opcion == 2:
                    if volumen is not None:
                        print(f"El volumen del cilindro es: {volumen}")
                    else:
                        print("Primero debe calcular el volumen.")
                elif opcion == 3:
                    print("saliendo del programa...")
                    break
            except ValueError:
                print("Entrada inválida. Por favor ingrese un número válido.")
            except Exception as e:
                print(f"Ocurrió un error: {e}")
              
def ejecutar():
    ejercicio4.main_cilindro()
ejecutar()