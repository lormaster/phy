class ConvertirLibrasAKilogramos:
    def calcular(self, libras):
        tasa_conversion = 0.453592  # 1 libra = 0.453592 kg
        kilogramos = libras * tasa_conversion
        return kilogramos
    
    def main_conversion():
        kilogramos = None
        libras_ingresadas = None
        instancia = ConvertirLibrasAKilogramos()
        
        while True:
            print("\n=== CONVERSOR DE LIBRAS A KILOGRAMOS ===")
            print("1. Convertir libras a kilogramos")
            print("2. Mostrar el resultado de la conversión")
            print("3. Mostrar cómo se calcula")
            print("4. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                try:
                    libras = float(input("Ingrese la cantidad en libras: "))
                    if libras < 0:
                        print("Error: No se pueden convertir valores negativos.")
                        continue
                    kilogramos = instancia.calcular(libras)
                    libras_ingresadas = libras
                    print(f"{libras} libras han sido convertidas a kilogramos.")
                except ValueError:
                    print("Error: Por favor ingrese un valor numérico válido.")
                    
            elif opcion == "2":
                if kilogramos is not None and libras_ingresadas is not None:
                    print(f"El resultado de la conversión es: {libras_ingresadas} lb = {kilogramos:.2f} kg")
                else:
                    print("Primero debe realizar una conversión.")
                    
            elif opcion == "3":
                print("La conversión se realiza multiplicando las libras por 0.453592")
                print("Fórmula: kilogramos = libras × 0.453592")
                print("Donde:")
                print("  1 libra = 0.453592 kilogramos")
                print("  1 kilogramo = 2.20462 libras")
                
            elif opcion == "4":
                print("Saliendo del programa.")
                break
                
            else:
                print("Opción no válida. Por favor intente de nuevo.")

def ejecutar():
    ConvertirLibrasAKilogramos.main_conversion()

# Ejecutar el programa
ejecutar()