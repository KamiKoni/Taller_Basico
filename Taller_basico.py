continuar = True  
while continuar:
    print("="*94)
    print("Buenas tardes Usuario, Bienvenido al Sistema, elija un numero entre 1 y 31 para iniciar la funcion deseada ")
    print("="*94)
    print("""    
    1-Hola usuario: pide al usuario su nombre y edad. Luego imprime un mensaje: "Hola [nombre], tienes [edad] años."
    2-Suma de dos números.
    3-Área del triángulo.
    4-Conversor de grados Celsius a Fahrenheit.
    5-Tipo de dato: usar type() para mostrar el tipo de cada variable.
    6-Edad futura: pide la edad actual y muestra cuántos años tendrá el usuario dentro de 10 años.
    7-Mayor de edad.
    8-Número positivo, negativo o cero.
    9-Par o impar.
    10-Calculadora básica con +, -, *, /.
    11-Clasificador de notas (Excelente, Aprobado, Reprobado).
    12-Comparador de tres números: mayor y menor.
    13-Contar del 1 al 10.
    14-Sumatoria del 1 al n.
    15-Tabla de multiplicar.
    16-Contador regresivo con while.
    17-Adivina el número (usar random).
    18-Sumar hasta que el usuario escriba 0.
    19-Lista de frutas.
    20-Agregar y eliminar frutas.
    21-Buscar un elemento en la lista.
    22-Lista de números y promedio.
    23-Números pares: guardar solo los pares.
    24-Eliminar duplicados.
    25-Sistema de calificaciones.
    26-Carrito de compras.
    27-Cajero automático.
    28-Gestión de estudiantes (mini base de datos).
    29-Calculadora avanzada (usar funciones).
    30-Agenda de contactos (lista de diccionarios).
    31-Terminar el programa
          """)

    opcion = int(input("seleccione una opcion: "))

    if opcion==1:
        nombre = input("Por Favor, ingresa tu nombre usuario => ")
        edad = int(input("Por favor, ingresa tu edad usuuario => "))
        print(f"Hola {nombre}, tienes {edad} años.")
    elif opcion==2:
        print("La suma de 227 y 293 es => ", 227+ 293)
    elif  opcion== 3 :
        print("Calcularemos el area de un triangulo")
        altura = float(int("Dime la altura de tu triangulo en metros =>"))
        base = float(int("Dime la base de tu triangulo en metros =>"))
        area = (base * altura) / 2
        print("La area de tu triangulo es =>", area)   
    elif opcion== 4 :
        celsius = float(input("Dime la temperatura en grados celsius que convertiras a fahrenheit => "))
        fahrenheit = (celsius * 9/5) + 32
        print("La temperatura a grados fahrenheit es => ", fahrenheit)
    elif opcion== 5 :
        texto = "bla"
        flotante = 1.5
        entero = 2
        booleano = True
        print(type(texto), type(booleano), type(flotante), type(entero))
    elif opcion == 6 :
        edad_actual = int(input("Dime tu edad actual => "))
        edad_futura = edad_actual + 10
        print("En 10 años tendras =>", edad_futura)
    elif(opcion == 7):
        edad = int(input("Dime tu edad actual => "))
        if(edad >= 18):
            print("Eres mayor de edad")
        else:
            print("Eres menor de edad")
    elif(opcion == 8):
        numero = int(input("INgresa tu numero =>"))
        if(numero <0):
            print("El numero es positivo")
        elif(numero > 0):
            print("El numero es negativo")
        else:
            print("Tu numero es cero")
    elif(opcion == 9):
        numero = int(input("Dime tu numero => "))
        if(numero % 2 == 0):
            print("tu numero es par")
        else:
            print("Tu numero es impar")
    elif(opcion == 10):
        numero = int(input("Dime tu primer numero => "))
        numero_1=int(input("Dime tu segundo numero => "))
        operacion = input("Dime que operacion quieres hacer (+, -, *, /.) =>")
        resultado = numero, operacion ,numero_1
        print("El resultado es => ", resultado)