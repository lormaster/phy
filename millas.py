class ConvertirKilometrosAMillas:
    def calcular(self, kilometros):
        tasa_conversion = 0.621371  # 1 km = 0.621371 millas
        millas = kilometros * tasa_conversion
        return millas
    
    def main_conversion():
        millas = None
        kilometros_ingresados = None
        instancia = ConvertirKilometrosAMillas()
        
        while True:
            print("\n=== CONVERSOR DE KILÓMETROS A MILLAS ===")
            print("1. Convertir kilómetros a millas")
            print("2. Mostrar el resultado de la conversión")
            print("3. Mostrar cómo se calcula")
            print("4. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                try:
                    kilometros = float(input("Ingrese la cantidad en kilómetros: "))
                    millas = instancia.calcular(kilometros)
                    kilometros_ingresados = kilometros
                    print(f"{kilometros} kilómetros han sido convertidos a millas.")
                except ValueError:
                    print("Error: Por favor ingrese un valor numérico válido.")
                    
            elif opcion == "2":
                if millas is not None and kilometros_ingresados is not None:
                    print(f"El resultado de la conversión es: {kilometros_ingresados} km = {millas:.4f} millas")
                else:
                    print("Primero debe realizar una conversión.")
                    
            elif opcion == "3":
                print("La conversión se realiza multiplicando los kilómetros por 0.621371")
                print("Fórmula: millas = kilómetros × 0.621371")
                print("Donde:")
                print("  1 kilómetro = 0.621371 millas")
                print("  1 milla = 1.60934 kilómetros")
                
            elif opcion == "4":
                print("Saliendo del programa. ¡Hasta pronto!")
                break
                
            else:
                print("Opción no válida. Por favor intente de nuevo.")

def ejecutar():
    ConvertirKilometrosAMillas.main_conversion()

# Ejecutar el programa
ejecutar()