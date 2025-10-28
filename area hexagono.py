class CalcularAreaHexagono:
    def calcular(self, lado):

        raiz_tres = 1.73205080757
        apotema = (lado * raiz_tres) / 2
        
        # Perímetro del hexágono
        perimetro = 6 * lado
        
        # Área = (perímetro × apotema) / 2
        area = (perimetro * apotema) / 2
        return area, apotema, perimetro
    
    def main_area():
        area = None
        lado_ingresado = None
        apotema = None
        perimetro = None
        instancia = CalcularAreaHexagono()
        
        while True:
            print("\n=== CALCULADORA DE ÁREA DE HEXÁGONO REGULAR ===")
            print("1. Calcular área del hexágono")
            print("2. Mostrar el resultado del cálculo")
            print("3. Mostrar cómo se calcula")
            print("4. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                try:
                    lado = float(input("Ingrese la longitud del lado del hexágono: "))
                    area, apotema, perimetro = instancia.calcular(lado)
                    lado_ingresado = lado
                    print(f"Se ha calculado el área para un hexágono de lado {lado}.")
                except ValueError:
                    print("Error: Por favor ingrese un valor numérico válido.")
                    
            elif opcion == "2":
                if area is not None and lado_ingresado is not None:
                    print(f"El área del hexágono regular es: {area:.2f} unidades cuadradas")
                    print(f"Longitud del lado: {lado_ingresado}")
                    print(f"Apotema: {apotema:.2f}")
                    print(f"Perímetro: {perimetro:.2f}")
                else:
                    print("Primero debe realizar un cálculo.")
                    
            elif opcion == "3":
                print("MÉTODO DE CÁLCULO:")
                print("1. Calcular la apotema: apotema = lado × √3 ÷ 2")
                print("2. Calcular el perímetro: perímetro = 6 × lado")
                print("3. Calcular el área: área = (perímetro × apotema) ÷ 2")
                print("\nFórmula simplificada:")
                print("Área = (3 × √3 × lado²) ÷ 2")
                print("\nDonde √3 ≈ 1.73205080757")
                print("\nEjemplo para lado = 2:")
                print("  Apotema = 2 × 1.73205080757 ÷ 2 = 1.732")
                print("  Perímetro = 6 × 2 = 12")
                print("  Área = (12 × 1.732) ÷ 2 = 10.392")
                
            elif opcion == "4":
                print("Saliendo del programa.")
                break
                
            else:
                print("Opción no válida. Por favor intente de nuevo.")

def ejecutar():
    CalcularAreaHexagono.main_area()

# Ejecutar el programa
ejecutar()