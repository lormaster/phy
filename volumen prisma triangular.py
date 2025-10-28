class CalcularVolumenPrismaTriangular:
    def calcular(self, base_triangulo, altura_triangulo, longitud_prisma):
        # Calcular área de la base triangular
        area_base = (base_triangulo * altura_triangulo) / 2
        # Calcular volumen
        volumen = area_base * longitud_prisma
        return volumen, area_base
    
    def main_volumen():
        volumen = None
        area_base = None
        dimensiones = None
        instancia = CalcularVolumenPrismaTriangular()
        
        while True:
            print("\n=== CALCULADORA DE VOLUMEN DE PRISMA TRIANGULAR ===")
            print("1. Calcular volumen del prisma triangular")
            print("2. Mostrar el resultado del cálculo")
            print("3. Mostrar cómo se calcula")
            print("4. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                try:
                    base = float(input("Ingrese la base del triángulo: "))
                    altura_triang = float(input("Ingrese la altura del triángulo: "))
                    longitud = float(input("Ingrese la longitud del prisma: "))
                    
                    if base <= 0 or altura_triang <= 0 or longitud <= 0:
                        print("Error: Todos los valores deben ser mayores que cero.")
                        continue
                    
                    volumen, area_base = instancia.calcular(base, altura_triang, longitud)
                    dimensiones = (base, altura_triang, longitud)
                    print(f"Se ha calculado el volumen para un prisma triangular.")
                except ValueError:
                    print("Error: Por favor ingrese valores numéricos válidos.")
                    
            elif opcion == "2":
                if volumen is not None and dimensiones is not None:
                    base, altura_triang, longitud = dimensiones
                    print(f"El volumen del prisma triangular es: {volumen:.2f} unidades cúbicas")
                    print(f"Dimensiones:")
                    print(f"  Base del triángulo: {base}")
                    print(f"  Altura del triángulo: {altura_triang}")
                    print(f"  Longitud del prisma: {longitud}")
                    print(f"  Área de la base triangular: {area_base:.2f}")
                else:
                    print("Primero debe realizar un cálculo.")
                    
            elif opcion == "3":
                print("El volumen se calcula en dos pasos:")
                print("1. Calcular el área de la base triangular:")
                print("   Área_base = (base × altura_triángulo) ÷ 2")
                print("2. Calcular el volumen:")
                print("   Volumen = Área_base × longitud_prisma")
                print("\nFórmula completa:")
                print("Volumen = (base × altura_triángulo × longitud) ÷ 2")
                print("\nEjemplo:")
                print("  Si base=4, altura_triángulo=3, longitud=10")
                print("  Área_base = (4 × 3) ÷ 2 = 6")
                print("  Volumen = 6 × 10 = 60 unidades cúbicas")
                
            elif opcion == "4":
                print("Saliendo del programa.")
                break
                
            else:
                print("Opción no válida. Por favor intente de nuevo.")

def ejecutar():
    CalcularVolumenPrismaTriangular.main_volumen()

# Ejecutar el programa
ejecutar()