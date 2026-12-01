def generar_tabla(numero: int, limite: int) -> None:
    """Calcula e imprime la tabla de multiplicar desde 1 hasta el límite indicado."""
    print(f"\n--- Tabla del {numero} hasta el {limite} ---")
    for i in range(1, limite + 1):
        resultado = numero * i
        print(f"{numero} x {i} = {resultado}")
    print("-" * 35)


def iniciar_generador() -> None:
    """Orquesta la interacción con el usuario, valida entradas y controla el ciclo de ejecución."""
    print("⚙️ BIENVENIDO AL GENERADOR DE TABLAS DE MULTIPLICAR ⚙️")

    while True:
        try:
            numero = int(input("\nIngresa el número del que deseas la tabla: "))
            limite = int(input("Ingresa el límite hasta dónde multiplicar (mayor a 0): "))

            if limite <= 0:
                print("⚠️ El límite debe ser un número entero mayor a 0. Intenta de nuevo.")
                continue

        except ValueError:
            print("❌ Entrada inválida: por favor ingresa únicamente números enteros.")
            continue

        generar_tabla(numero, limite)

        continuar = input("¿Deseas calcular otra tabla? (s/n): ").strip().lower()
        if continuar != "s":
            print("\n¡Gracias por usar el generador! Hasta luego. 👋")
            break


if __name__ == "__main__":
    iniciar_generador()