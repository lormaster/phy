class area_trapecio:
    def calcular_area(self, base_mayor, base_menor, altura):
        area = ((base_mayor + base_menor) * altura) / 2
        return area
    def main_area():
       area=None
       intancia=area_trapecio()
       while True:
           print("\n == menu para  Calcular el area de un trapecio")
           print("1. Calcular area")
           print("2. mostrar area")
           print("3. salir")
           opcion=int(input("ingrese una opcion: "))                    
           if opcion==1:
                base_mayor=float(input("ingrese la base mayor: "))
                base_menor=float(input("ingrese la base menor: "))
                altura=float(input("ingrese la altura: "))
                area=intancia.calcular_area(base_mayor,base_menor,altura)
           elif opcion==2:
                if area is not None:
                     print(f"El area del trapecio es: {area}")
                else:
                     print("Primero debe calcular el area.")
           elif opcion==3:
                print("Saliendo del programa.")
                break
           else:
                print("Opcion no valida. Intente de nuevo.")
def ejecutar():
    area_trapecio.main_area()
ejecutar()
           
           