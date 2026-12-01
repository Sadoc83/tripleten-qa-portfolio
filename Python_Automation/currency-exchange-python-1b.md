
# 💱 Simulador de Conversión de Divisas y Dispensado ATM (Python)

* 📓 **Portafolio Visual:** [` Notion · Portafolio de Sadoc Guevara ↗ `](https://n9.cl/8yqi81)
* 💼 **LinkedIn:** [` LinkedIn · Izanami Sadoc Guevara ↗ `](https://n9.cl/nc2s11)
* 📧 **Correo:** [` izanamisadoc@gmail.com ↗ `](mailto:izanamisadoc@gmail.com)


## 🎫 Contexto Técnico e Historia de Usuario

**Motivo de la Solución:**
En sistemas financieros y terminales de autoservicio (ATM / Casas de Cambio), un error de redondeo o una mala distribución de billetes genera descuadres contables críticos. Desarrollé este script en Python como base algorítmica para simular la lógica de negocio de una máquina de cambio (**USD → EUR**), aplicando aritmética modular para descomponer automáticamente un monto decimal en denominaciones físicas exactas (`€10`, `€1` y fraccionario en monedas).

> **User Story:** *"Como **Cliente de una casa de cambio automatizada**, quiero **ingresar un monto en dólares y visualizar el cálculo exacto en euros desglosado por billetes de €10, €1 y monedas**, para **verificar la transparencia del tipo de cambio y auditar el efectivo que voy a recibir**."*

---

## ⚙️ Algoritmo de Dispensado y Operadores Aplicados

Para resolver el desglose de efectivo sin utilizar estructuras complejas, se implementó una cadena lógica basada en operadores aritméticos nativos de Python:

| Paso del Proceso | Operación / Fórmula | Propósito Técnico | Ejemplo (`$210.00 USD` a `0.88`) |
| :--- | :--- | :--- | :---: |
| **1. Conversión Base** | `dolares * 0.88` | Calcula el monto bruto equivalente en Euros (`float`). | `€184.80` |
| **2. Billetes de €10** | `euros_a_recibir // 10` | **División entera (`//`):** Extrae la cantidad máxima de decenas exactas. | `18` billetes (`€180.00`) |
| **3. Billetes de €1** | `(euros - (b10 * 10)) // 1` | Aísla el remanente menor a diez y extrae las unidades enteras. | `4` billetes (`€4.00`) |
| **4. Saldo en Monedas** | `euros_a_recibir % 1` | **Operador Módulo (`%`):** Captura exclusivamente la fracción decimal. | `€0.80` en monedas |

---

## 🛡️ Enfoque de Calidad y Precisión Numérica (Mentalidad QA)

Al auditar operaciones financieras en Python, se identificaron y controlaron dos riesgos técnicos clave:

* **Control de Punto Flotante (`IEEE 754`):** En Python, operaciones decimales como `184.80 % 1` pueden arrojar residuos binarios (`0.8000000000000114`). Se validó el comportamiento crudo en el cuaderno exploratorio y se aplicó redondeo controlado (`round(valor, 2)`) en el script productivo para garantizar integridad contable.
* **Validación de Suma de Control (Check-Sum):** Verificación matemática de que la reconstrucción de los componentes entregados (`(18 * 10) + (4 * 1) + 0.80`) sea idéntica al monto total convertido (`€184.80`), descartando pérdida o creación fantasma de centavos.

---

## 📂 Artefactos Relacionados
`currency-exchange-python-1b.md` — Especificación de lógica aritmética, algoritmo de dispensado y control de precisión financiera.
* 🐍 **[Script Productivo con Formato Financiero (`conversor_divisas.py`)](./conversor_divisas.py)**
* 📓 **[Cuaderno Exploratorio Original (`conversor_de_divisas.ipynb`)](./conversor_de_divisas.ipynb)**