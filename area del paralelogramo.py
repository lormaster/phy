class CalcularAreaParalelogramo:
    def calcular(self, base, altura):
        area = base * altura
        return area
    
    def main_area():
        area = None
        dimensiones = None
        instancia = CalcularAreaParalelogramo()
        
        while True:
            print("\n=== CALCULADORA DE ÁREA DE PARALELOGRAMO ===")
            print("1. Calcular área del paralelogramo")
            print("2. Mostrar el resultado del cálculo")
            print("3. Mostrar cómo se calcula")
            print("4. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                try:
                    base = float(input("Ingrese la longitud de la base: "))
                    altura = float(input("Ingrese la altura del paralelogramo: "))
                    area = instancia.calcular(base, altura)
                    dimensiones = (base, altura)
                    print(f"Se ha calculado el área para un paralelogramo de base {base} y altura {altura}.")
                except ValueError:
                    print("Error: Por favor ingrese valores numéricos válidos.")
                    
            elif opcion == "2":
                if area is not None and dimensiones is not None:
                    base, altura = dimensiones
                    print(f"El área del paralelogramo es: {area:.2f} unidades cuadradas")
                    print(f"Dimensiones: base = {base}, altura = {altura}")
                else:
                    print("Primero debe realizar un cálculo.")
                    
            elif opcion == "3":
                print("El área se calcula multiplicando la base por la altura")
                print("Fórmula: Área = base × altura")
                print("\nEjemplos:")
                print("  Si base=8 y altura=5 → Área = 8 × 5 = 40")
                print("  Si base=12 y altura=7 → Área = 12 × 7 = 84")
                print("  Si base=6.5 y altura=4 → Área = 6.5 × 4 = 26")
                
            elif opcion == "4":
                print("Saliendo del programa.")
                break
                
            else:
                print("Opción no válida. Por favor intente de nuevo.")

def ejecutar():
    CalcularAreaParalelogramo.main_area()

# Ejecutar el programa
ejecutar()