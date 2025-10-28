class CalcularAreaCuadrado:
    def calcular(self, lado):
        area = lado * lado
        return area
    
    def main_area():
        area = None
        lado_ingresado = None
        instancia = CalcularAreaCuadrado()
        
        while True:
            print("\n=== CALCULADORA DE ÁREA DE CUADRADO ===")
            print("1. Calcular área del cuadrado")
            print("2. Mostrar el resultado del cálculo")
            print("3. Mostrar cómo se calcula")
            print("4. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                try:
                    lado = float(input("Ingrese la longitud del lado del cuadrado: "))
                    area = instancia.calcular(lado)
                    lado_ingresado = lado
                    print("Se ha calculado el área para un cuadrado de lado {lado}.")
                except ValueError:
                    print("Error: Por favor ingrese un valor numérico válido.")
                    
            elif opcion == "2":
                if area is not None and lado_ingresado is not None:
                    print(f"El área del cuadrado con lado {lado_ingresado} es: {area:.2f} unidades cuadradas")
                else:
                    print("Primero debe realizar un cálculo.")
                    
            elif opcion == "3":
                print("El área se calcula elevando al cuadrado la longitud del lado")
                print("Fórmula: Área = lado × lado")
                print("Fórmula: Área = lado²")
                print("\nEjemplos:")
                print("  Si el lado es 5 → Área = 5 × 5 = 25")
                print("  Si el lado es 3 → Área = 3 × 3 = 9")
                print("  Si el lado es 7 → Área = 7 × 7 = 49")
                
            elif opcion == "4":
                print("Saliendo del programa.")
                break
                
            else:
                print("Opción no válida. Por favor intente de nuevo.")

def ejecutar():
    CalcularAreaCuadrado.main_area()

# Ejecutar el programa
ejecutar()