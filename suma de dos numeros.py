class SumarDosNumeros:
    def calcular(self, numero1, numero2):
        suma = numero1 + numero2
        return suma
    
    def main_suma():
        resultado = None
        numeros_ingresados = None
        instancia = SumarDosNumeros()
        
        while True:
            print("\n=== CALCULADORA DE SUMA ===")
            print("1. Ingresar números y sumar")
            print("2. Mostrar el resultado")
            print("3. Mostrar cómo se calcula")
            print("4. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                try:
                    num1 = float(input("Ingrese el primer número: "))
                    num2 = float(input("Ingrese el segundo número: "))
                    
                    resultado = instancia.calcular(num1, num2)
                    numeros_ingresados = (num1, num2)
                    print(f"Se han sumado los números {num1} y {num2}.")
                except ValueError:
                    print("Error: Por favor ingrese valores numéricos válidos.")
                    
            elif opcion == "2":
                if resultado is not None and numeros_ingresados is not None:
                    num1, num2 = numeros_ingresados
                    print(f"El resultado de la suma es: {num1} + {num2} = {resultado}")
                else:
                    print("Primero debe ingresar números y realizar la suma.")
                    
            elif opcion == "3":
                print("La suma se realiza usando el operador '+'")
                print("Fórmula: resultado = número1 + número2")
                print("\nPropiedades de la suma:")
                print("• Conmutativa: a + b = b + a")
                print("• Asociativa: (a + b) + c = a + (b + c)")
                print("• Elemento neutro: a + 0 = a")
                print("\nEjemplos:")
                print("  5 + 3 = 8")
                
            elif opcion == "4":
                print("Saliendo del programa.")
                break
                
            else:
                print("Opción no válida. Por favor intente de nuevo.")

def ejecutar():
    SumarDosNumeros.main_suma()

# Ejecutar el programa
ejecutar()