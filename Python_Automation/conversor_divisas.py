# Configuración de sesión y parámetros de entrada
user_name: str = "Sadoc"
date: str = "9 de Octubre"
saludo: str = "¡Hola!"
tasa_cambio_eur: float = 0.88
dolares: float = 210.00

# Construcción de mensaje de bienvenida
bienvenida: str = f"{saludo} {user_name}, hoy es {date}. ¡Bienvenido al servicio de divisas Urban Exchanges!"

# Cálculo de conversión y desglose de dispensado (Denominaciones: €10, €1 y monedas)
euros_a_recibir: float = round(dolares * tasa_cambio_eur, 2)
billetes_10: int = int(euros_a_recibir // 10)
billetes_1: int = int((euros_a_recibir - (billetes_10 * 10)) // 1)
monedas: float = round(euros_a_recibir % 1, 2)

# Generación de comprobante en consola
print(bienvenida)
print("-" * 45)
print(f"Dólares entregados:      ${dolares:.2f} USD")
print(f"Total a recibir:         €{euros_a_recibir:.2f} EUR (Tasa: {tasa_cambio_eur})")
print("-" * 45)
print("Detalle de dispensado físico:")
print(f"  • Billetes de €10:     {billetes_10}")
print(f"  • Billetes de €1:      {billetes_1}")
print(f"  • Saldo en monedas:    €{monedas:.2f}")
print("-" * 45)
print(f"¡Gracias por usar Urban Exchanges, vuelve pronto, {user_name}!")