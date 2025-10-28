def obtener_datos_usuario():
    """
    Obtiene la base y altura del triángulo del usuario
    Retorna: tupla con (base, altura)
    """
    print("\n" + "="*50)
    print("INGRESO DE DATOS DEL TRIÁNGULO")
    print("="*50)
    
    # Entrada de datos con validación
    while True:
        try:
            base = float(input("Ingrese la base del triángulo: "))
            altura = float(input("Ingrese la altura del triángulo: "))
            
            # Validar que los valores sean positivos
            if base > 0 and altura > 0:
                return base, altura
            else:
                print("❌ Error: La base y altura deben ser valores positivos.")
        except ValueError:
            print("❌ Error: Por favor ingrese números válidos.")


def calcular_area(base, altura):
    """
    Calcula el área de un triángulo usando la fórmula: (base * altura) / 2
    Parámetros: base (float), altura (float)
    Retorna: área (float)
    """
    # Procesamiento: aplicar fórmula matemática
    area = (base * altura) / 2
    return area


def mostrar_resultado(base, altura, area):
    """
    Muestra los datos y el resultado del cálculo
    Parámetros: base, altura, area (todos float)
    """
    print("\n" + "="*50)
    print("RESULTADO DEL CÁLCULO")
    print("="*50)
    print(f"Base del triángulo: {base:.2f}")
    print(f"Altura del triángulo: {altura:.2f}")
    print(f"Área del triángulo: {area:.2f}")
    print("="*50)


def menu_continuar():
    """
    Muestra opciones para continuar, regresar o salir
    Retorna: opción elegida (int)
    """
    print("\n¿Qué desea hacer ahora?")
    print("1. Calcular otro triángulo")
    print("2. Regresar al menú principal")
    print("3. Salir del programa")
    
    while True:
        try:
            opcion = int(input("Seleccione una opción (1-3): "))
            if 1 <= opcion <= 3:
                return opcion
            else:
                print("❌ Opción no válida. Intente nuevamente.")
        except ValueError:
            print("❌ Por favor ingrese un número válido.")


def calcular_area_triangulo():
    """
    Función principal que coordina el cálculo del área del triángulo
    """
    print("🔺 CALCULADORA DE ÁREA DE TRIÁNGULO 🔺")
    
    while True:
        # Paso 1: Obtener datos de entrada
        base, altura = obtener_datos_usuario()
        
        # Paso 2: Procesar - calcular el área
        area = calcular_area(base, altura)
        
        # Paso 3: Mostrar resultado
        mostrar_resultado(base, altura, area)
        
        # Paso 4: Preguntar al usuario qué desea hacer
        opcion = menu_continuar()
        
        if opcion == 2:
            return  # Regresar al menú anterior
        elif opcion == 3:
            print("¡Gracias por usar el programa! 👋")
            exit()  # Salir del programa
        # Si opción es 1, continuará en el bucle


def menu_principal():
    """
    Menú principal del programa (para futuras expansiones)
    """
    while True:
        print("\n" + "🌟" * 25)
        print("🌟        MENÚ PRINCIPAL        🌟")
        print("🌟" * 25)
        print("1. Calcular área de triángulo")
        print("2. Salir")
        
        try:
            opcion = int(input("Seleccione una opción: "))
            
            if opcion == 1:
                calcular_area_triangulo()
            elif opcion == 2:
                print("¡Hasta pronto! 👋")
                break
            else:
                print("❌ Opción no válida. Intente nuevamente.")
                
        except ValueError:
            print("❌ Por favor ingrese un número válido.")


# Ejecutar el programa
if __name__ == "__main__":
    menu_principal()