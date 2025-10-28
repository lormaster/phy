class area_rectangulo:
     def calcular_area_rectangulo(self, base, altura):
         return base * altura
     def main_rectangulo():
         area = None
         instancia = area_rectangulo()
         while True:
             print("\n == menu de area del rectangulo")
             print("1. Calcular area del rectangulo")
             print("mostrar area del rectangulo")
             print("3. salir") 
             opcion = int(input("ingrese una opcion: "))
             if opcion == 1:
                 base = float(input("ingrese la base del rectangulo: "))
                 altura = float(input("ingrese la altura del rectangulo: "))
                 area = instancia.calcular_area_rectangulo(base, altura)
             elif opcion == 2:
                 if area is not None:
                     print(f"El area del rectangulo es: {area}")
                 else:
                     print("Primero debe calcular el area.")
             elif opcion == 3:
                 print("saliendo del programa...")
                 break
             else:
                 print("opcion no valida, intente de nuevo.")
def ejecutar():
    area_rectangulo.main_rectangulo()
ejecutar()
            