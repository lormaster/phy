class ConvertirLitrosAGalones:
    def calcular(self, litros):
        tasa_conversion = 0.264172  # 1 litro = 0.264172 galones
        galones = litros * tasa_conversion
        return galones
    
    def main_conversion():
        galones = None
        litros_ingresados = None
        instancia = ConvertirLitrosAGalones()
        
        while True:
            print("\n=== CONVERSOR DE LITROS A GALONES ===")
            print("1. Convertir litros a galones")
            print("2. Mostrar el resultado de la conversión")
            print("3. Mostrar cómo se calcula")
            print("4. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                try:
                    litros = float(input("Ingrese la cantidad en litros: "))
                    if litros < 0:
                        print("Error: No se pueden convertir valores negativos.")
                        continue
                    galones = instancia.calcular(litros)
                    litros_ingresados = litros
                    print(f"{litros} litros han sido convertidos a galones.")
                except ValueError:
                    print("Error: Por favor ingrese un valor numérico válido.")
                    
            elif opcion == "2":
                if galones is not None and litros_ingresados is not None:
                    print(f"El resultado de la conversión es: {litros_ingresados} L = {galones:.2f} gal")
                else:
                    print("Primero debe realizar una conversión.")
                    
            elif opcion == "3":
                print("La conversión se realiza multiplicando los litros por 0.264172")
                print("Fórmula: galones = litros × 0.264172")
                print("Donde:")
                print("  1 litro = 0.264172 galones")
                print("  1 galón = 3.78541 litros")
                
            elif opcion == "4":
                print("Saliendo del programa.")
                break
                
            else:
                print("Opción no válida. Por favor intente de nuevo.")

def ejecutar():
    ConvertirLitrosAGalones.main_conversion()

# Ejecutar el programa
ejecutar()