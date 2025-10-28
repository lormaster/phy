class CalcularVolumenCubo:
    def calcular(self, lado):
        volumen = lado ** 3
        return volumen
    
    def main_volumen():
        volumen = None
        lado_ingresado = None
        instancia = CalcularVolumenCubo()
        
        while True:
            print("\n=== CALCULADORA DE VOLUMEN DE CUBO ===")
            print("1. Calcular volumen del cubo")
            print("2. Mostrar el resultado del cálculo")
            print("3. Mostrar cómo se calcula")
            print("4. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                try:
                    lado = float(input("Ingrese la longitud del lado del cubo: "))
                  
                    volumen = instancia.calcular(lado)
                    lado_ingresado = lado
                    print(f"Se ha calculado el volumen para un cubo de lado {lado}.")
                except ValueError:
                    print("Error: Por favor ingrese un valor numérico válido.")
                    
            elif opcion == "2":
                if volumen is not None and lado_ingresado is not None:
                    print(f"El volumen del cubo es: {volumen:.2f} unidades cúbicas")
                    print(f"Longitud del lado: {lado_ingresado}")
                else:
                    print("Primero debe realizar un cálculo.")
                    
            elif opcion == "3":
                print("El volumen se calcula elevando al cubo la longitud del lado")
                print("Fórmula: Volumen = lado × lado × lado")
                print("Fórmula: Volumen = lado³")
                print("\nEjemplos:")
                print("  Si el lado es 2 → Volumen = 2 × 2 × 2 = 8")
                print("  Si el lado es 3 → Volumen = 3 × 3 × 3 = 27")
                print("  Si el lado es 5 → Volumen = 5 × 5 × 5 = 125")
                
            elif opcion == "4":
                print("Saliendo del programa.")
                break
                
            else:
                print("Opción no válida. Por favor intente de nuevo.")

def ejecutar():
    CalcularVolumenCubo.main_volumen()

# Ejecutar el programa
ejecutar()