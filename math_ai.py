import sympy as sp

print("=" * 40)
print("          MATH AI 🤖")
print("   Tu profesor de matemáticas")
print("=" * 40)

x = sp.symbols('x')

def calcular():
    print("\n¿Qué quieres hacer?")
    print("1. Resolver una operación")
    print("2. Simplificar una expresión")
    print("3. Resolver una ecuación")
    print("4. Salir")

    opcion = input("\nElige: ")

    if opcion == "1":
        op = input("Escribe tu operación: ")
        print("Resultado:", sp.sympify(op))

    elif opcion == "2":
        op = input("Escribe una expresión: ")
        print("Resultado:", sp.simplify(op))

    elif opcion == "3":
        op = input("Escribe una ecuación (ejemplo: 2*x=10): ")
        izquierda, derecha = op.split("=")
        resultado = sp.solve(
            sp.Eq(sp.sympify(izquierda),
                  sp.sympify(derecha)), x
        )
        print("Solución:", resultado)

    elif opcion == "4":
        print("¡Hasta pronto!")
        return False

    else:
        print("Opción no válida")

    return True

while True:
    if not calcular():
        break
