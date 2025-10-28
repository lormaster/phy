class RestarDosNumeros:
    def calcular(self, numero1, numero2):
        resta = numero1 - numero2
        return resta
    
    def main_resta():
        resultado = None
        numeros_ingresados = None
        instancia = RestarDosNumeros()
        
        while True:
            print("\n=== CALCULADORA DE RESTA ===")
            print("1. Ingresar números y restar")
            print("2. Mostrar el resultado")
            print("3. Mostrar cómo se calcula")
            print("4. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                try:
                    num1 = float(input("Ingrese el primer número : "))
                    num2 = float(input("Ingrese el segundo número : "))
                    
                    resultado = instancia.calcular(num1, num2)
                    numeros_ingresados = (num1, num2)
                    print(f"Se ha calculado {num1} - {num2}.")
                except ValueError:
                    print("Error: Por favor ingrese valores numéricos válidos.")
                    
            elif opcion == "2":
                if resultado is not None and numeros_ingresados is not None:
                    num1, num2 = numeros_ingresados
                    print(f"El resultado de la resta es: {num1} - {num2} = {resultado}")
                else:
                    print("Primero debe ingresar números y realizar la resta.")
                    
            elif opcion == "3":
                print("La resta se realiza usando el operador '-'")
                print("Fórmula: resultado = minuendo - sustraendo")
                print("\nTérminos de la resta:")
                print("• Minuendo: Número al que se le resta")
                print("• Sustraendo: Número que se resta")
                print("• Diferencia: Resultado de la resta")
                print("\nEjemplo:")
                print("  10 - 4 = 6")

            elif opcion == "4":
                print("Saliendo del programa.")
                break
                
            else:
                print("Opción no válida. Por favor intente de nuevo.")

def ejecutar():
    RestarDosNumeros.main_resta()

# Ejecutar el programa
ejecutar()