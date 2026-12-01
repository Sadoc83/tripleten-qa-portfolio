# función modular, Type Hints, validación de frontera de 10 palabras
# y soporte para vocales acentuadas

def analizar_texto(mensaje: str) -> None:
    """Ejecuta un análisis léxico y estructural completo sobre una cadena de texto."""
    # 1. Métricas de longitud
    caracteres_totales: int = len(mensaje)
    total_sin_espacios: int = len(mensaje.replace(" ", ""))

    # 2. Conteo de vocales (Normalización con .lower() e inclusión de acentos)
    texto_normalizado: str = mensaje.lower()
    vocales: dict[str, int] = {
        "a": texto_normalizado.count("a") + texto_normalizado.count("á"),
        "e": texto_normalizado.count("e") + texto_normalizado.count("é"),
        "i": texto_normalizado.count("i") + texto_normalizado.count("í"),
        "o": texto_normalizado.count("o") + texto_normalizado.count("ó"),
        "u": texto_normalizado.count("u") + texto_normalizado.count("ú") + texto_normalizado.count("ü"),
    }
    total_vocales: int = sum(vocales.values())

    # 3. Tokenización y transformaciones estructurales
    palabras: list[str] = mensaje.split()
    total_palabras: int = len(palabras)
    mensaje_sin_primera: str = " ".join(palabras[1:])
    mensaje_con_guiones: str = "-".join(palabras)  # Evita múltiples guiones si hay espacios dobles
    mensaje_invertido: str = mensaje.swapcase()

    # 4. Dashboard de salida estilo QA
    print("\n" + "=" * 70)
    print(" 📊  REPORTE COMPLETO: ANALIZADOR LÉXICO DE TEXTO  📊")
    print("=" * 70 + "\n")

    print(f"🔹 1. TOTAL DE CARACTERES EN EL TEXTO:")
    print(f"      ↳ {caracteres_totales} caracteres (incluyendo espacios).\n")

    print(f"🔹 2. CARACTERES PUROS:")
    print(f"      ↳ {total_sin_espacios} caracteres (excluyendo espacios).\n")

    print(f"🔹 3. CONTEO DE VOCALES GENERAL:")
    print(f"      ↳ Total: {total_vocales} vocales encontradas.")
    for vocal, cantidad in vocales.items():
        print(f"\t• {vocal} = {cantidad} veces")
    print()

    print(f"🔹 4. TOTAL DE PALABRAS:")
    print(f"      ↳ El texto contiene: {total_palabras} palabras.\n")

    print(f"🔹 5. TEXTO TRUNCADO (Sin primera palabra):")
    print(f"      ↳ \"{mensaje_sin_primera}\"\n")

    print(f"🔹 6. FORMATO SLUG / CADENA (Espacios por guiones):")
    print(f"      ↳ {mensaje_con_guiones}\n")

    print(f"🔹 7. EFECTO ESPEJO (Inversión de mayúsculas/minúsculas):")
    print(f"      ↳ {mensaje_invertido}\n")

    print("=" * 70)
    print("✅ 8. ¡PROCESAMIENTO FINALIZADO DE FORMA EXITOSA! SISTEMA EN ESPERA.")
    print("=" * 70 + "\n")


def iniciar_analizador() -> None:
    """Captura la entrada del usuario y valida la regla de negocio (>= 10 palabras)."""
    while True:
        mensaje = input("📝 Ingresa un texto o sentencia de al menos 10 palabras: ").strip()
        palabras = mensaje.split()

        if len(palabras) < 10:
            print(f"⚠️ Validación fallida: ingresaste {len(palabras)} palabras. Se requieren mínimo 10.\n")
            continue

        analizar_texto(mensaje)
        break


if __name__ == "__main__":
    iniciar_analizador()