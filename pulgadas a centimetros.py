class ConvertirPulgadasACentimetros:
    def calcular(self, pulgadas):
        tasa_conversion = 2.54  # 1 pulgada = 2.54 cm
        centimetros = pulgadas * tasa_conversion
        return centimetros
    
    def main_conversion():
        centimetros = None
        pulgadas_ingresadas = None
        instancia = ConvertirPulgadasACentimetros()
        
        while True:
            print("\n=== CONVERSOR DE PULGADAS A CENTÍMETROS ===")
            print("1. Convertir pulgadas a centímetros")
            print("2. Mostrar el resultado de la conversión")
            print("3. Mostrar cómo se calcula")
            print("4. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                try:
                    pulgadas = float(input("Ingrese la cantidad en pulgadas: "))
                    centimetros = instancia.calcular(pulgadas)
                    pulgadas_ingresadas = pulgadas
                    print(f"{pulgadas} pulgadas han sido convertidas a centímetros.")
                except ValueError:
                    print("Error: Por favor ingrese un valor numérico válido.")
                    
            elif opcion == "2":
                if centimetros is not None and pulgadas_ingresadas is not None:
                    print(f"El resultado de la conversión es: {pulgadas_ingresadas} in = {centimetros:.2f} cm")
                else:
                    print("Primero debe realizar una conversión.")
                    
            elif opcion == "3":
                print("La conversión se realiza multiplicando las pulgadas por 2.54")
                print("Fórmula: centímetros = pulgadas × 2.54")
                print("Donde:")
                print("  1 pulgada = 2.54 centímetros")
                print("  1 centímetro = 0.3937 pulgadas")
                
            elif opcion == "4":
                print("Saliendo del programa.")
                break
                
            else:
                print("Opción no válida. Por favor intente de nuevo.")

def ejecutar():
    ConvertirPulgadasACentimetros.main_conversion()

# Ejecutar el programa
ejecutar()