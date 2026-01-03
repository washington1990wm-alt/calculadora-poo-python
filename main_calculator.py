
from calculadora.calculator import Calculadora


calc = Calculadora()

def mostrar_menu():
    print("\n--- CALCULADORA ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("0. Salir")

calc = Calculadora()

while True:
    mostrar_menu()
    opcion = input("Elige una opción: ")

    if opcion == "0":
        print("Hasta Pronto 👋")
        break

    if opcion not in ["1", "2", "3", "4"]:
        print("Opción inválida")
        continue

    try:
        a = float(input("Ingresa el primer número: "))
        b = float(input("Ingresa el segundo número: "))

        if opcion == "1":
            resultado = calc.sumar(a, b)
        elif opcion == "2":
            resultado = calc.restar(a, b)
        elif opcion == "3":
            resultado = calc.multiplicar(a, b)
        elif opcion == "4":
            resultado = calc.dividir(a, b)

        print("Resultado:", resultado)

    except ValueError:
        print("Error: debes ingresar números")
