class CalcularVolumenPrisma:
    def calcular(self, longitud, ancho, altura):
        volumen = longitud * ancho * altura
        return volumen
    
    def main_volumen():
        volumen = None
        instancia = CalcularVolumenPrisma()
        
        while True:
            print("\n=== CALCULADORA DE VOLUMEN DE PRISMA RECTANGULAR ===")
            print("1. Calcular volumen")
            print("2. Mostrar el resultado del cálculo")
            print("3. Mostrar cómo se calcula")
            print("4. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                try:
                    longitud = float(input("Ingrese la longitud del prisma: "))
                    ancho = float(input("Ingrese el ancho del prisma: "))
                    altura = float(input("Ingrese la altura del prisma: "))
                    
                    volumen = instancia.calcular(longitud, ancho, altura)
                    print(f"Se han ingresado las dimensiones: {longitud} x {ancho} x {altura}")
                except ValueError:
                    print("Error: Por favor ingrese valores numéricos válidos.")
                    
            elif opcion == "2":
                if volumen is not None:
                    print(f"El volumen del prisma rectangular es: {volumen:.2f} unidades cúbicas")
                else:
                    print("Primero debe realizar un cálculo.")
                    
            elif opcion == "3":
                print("El volumen se calcula multiplicando: longitud × ancho × altura")
                print("Fórmula: V = l × a × h")
                print("Donde:")
                print("  V = Volumen")
                print("  l = Longitud")
                print("  a = Ancho") 
                print("  h = Altura")
                
            elif opcion == "4":
                print("Saliendo del programa.")
                break
                
            else:
                print("Opción no válida. Por favor intente de nuevo.")

def ejecutar():
    CalcularVolumenPrisma.main_volumen()

# Ejecutar el programa
ejecutar()