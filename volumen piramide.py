class CalcularVolumenPiramide:
    def calcular(self, longitud_base, ancho_base, altura):
        area_base = longitud_base * ancho_base
        volumen = (area_base * altura) / 3
        return volumen
    
    def main_volumen():
        volumen = None
        dimensiones = None
        instancia = CalcularVolumenPiramide()
        
        while True:
            print("\n=== CALCULADORA DE VOLUMEN DE PIRÁMIDE ===")
            print("1. Calcular volumen de la pirámide")
            print("2. Mostrar el resultado del cálculo")
            print("3. Mostrar cómo se calcula")
            print("4. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                try:
                    longitud = float(input("Ingrese la longitud de la base: "))
                    ancho = float(input("Ingrese el ancho de la base: "))
                    altura = float(input("Ingrese la altura de la pirámide: "))

                    
                    volumen = instancia.calcular(longitud, ancho, altura)
                    dimensiones = (longitud, ancho, altura)
                    print(f"Se han calculado el volumen para una pirámide de base {longitud}×{ancho} y altura {altura}.")
                except ValueError:
                    print("Error: Por favor ingrese valores numéricos válidos.")
                    
            elif opcion == "2":
                if volumen is not None and dimensiones is not None:
                    longitud, ancho, altura = dimensiones
                    print(f"El volumen de la pirámide es: {volumen:.2f} unidades cúbicas")
                    print(f"Dimensiones: base {longitud}×{ancho}, altura {altura}")
                else:
                    print("Primero debe realizar un cálculo.")
                    
            elif opcion == "3":
                print("El volumen se calcula con la fórmula: V = (Área_base × Altura) ÷ 3")
                print("Donde:")
                print("  Área_base = Longitud_base × Ancho_base")
                print("  Volumen = (Longitud × Ancho × Altura) ÷ 3")
                print("\nEjemplo:")
                print("  Si longitud=6, ancho=4, altura=9")
                print("  Área_base = 6 × 4 = 24")
                print("  Volumen = (24 × 9) ÷ 3 = 72 unidades cúbicas")
                
            elif opcion == "4":
                print("Saliendo del programa.")
                break
                
            else:
                print("Opción no válida. Por favor intente de nuevo.")

def ejecutar():
    CalcularVolumenPiramide.main_volumen()

# Ejecutar el programa
ejecutar()