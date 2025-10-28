class grados_fahrenheit:
    def pasar_a_farenheit(self, grados_celsius):
        return (grados_celsius * 9/5) + 32
    def main_faranheit(self):
        celsius=None
        instancia=grados_fahrenheit()
        while True:
            print("\n == menu para calcular grados fahrenheint == ")
            print("1. Convertir grados celsius a fahrenheit")
            print("2. mostrar formula de conversion")
            print("3. mostrar resultado")
            print("4. salir")
            opcion=int(input("ingrese una opcion: "))
            if opcion==1:
                celsius=float(input("ingrese los grados celsius a convertir: "))
            elif opcion==2:
                print("La formula para convertir grados celsius a fahrenheit es: (C * 9/5) + 32")
            elif opcion==3:
                if celsius is not None:
                    resultado=instancia.pasar_a_farenheit(celsius)
                    print(f"{celsius} grados celsius son {resultado} grados fahrenheit.")
                else:
                    print("Primero debe ingresar los grados celsius a convertir.")
            elif opcion==4:
                print("Saliendo del programa.")
                break
            else:
                print("Opcion no valida, intente de nuevo.")
def ejecutar():
    instancia=grados_fahrenheit()
    instancia.main_faranheit()

ejecutar()