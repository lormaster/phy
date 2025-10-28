class ejercicio2:
    def calcular_volumen_esfere(self, radio):
        import math
        return (4/3) * math.pi * (radio ** 3)

    
    def main_esfera():
        volumen = None
        instancia = ejercicio2()
        while True:
            print("\n == menu de la esfera")
            print("1. Calcular volumen de una esfera")
            print("2. mostrar volumen calculado")
            print("3. salir")
            opcion = int(input("ingrese una opcion: "))
            if opcion == 1:
                radio = float(input("ingrese el radio de la esfera: "))
                volumen = instancia.calcular_volumen_esfere(radio)
            elif opcion == 2:
                if volumen is not None:
                    print(f"El volumen de la esfera es: {volumen}")
                else:
                    print("Primero debe calcular el volumen.")
            elif opcion == 3:
                break
            else:
                print("opcion no valida, intente de nuevo.")
def ejecutar():
    ejercicio2.main_esfera()
ejecutar()
 