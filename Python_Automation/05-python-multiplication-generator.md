# 🧮 Generador de Tablas de Multiplicar Interactivas (CLI en Python)

* 📓 **Portafolio Visual:** [` Notion · Portafolio de Sadoc Guevara ↗ `](https://n9.cl/ccrgo8)
* 💼 **LinkedIn:** [` LinkedIn · Izanami Sadoc Guevara ↗ `](https://www.linkedin.com/in/izanami-sadoc-guevara-casillas/)
* 📧 **Correo:** [` izanamisadoc@gmail.com ↗ `](mailto:izanamisadoc@gmail.com)


## 🎫 Contexto Técnico e Historia de Usuario

**Motivo de la Solución:**
Como parte de mi ruta continua hacia **QA Automation**, desarrollé esta herramienta en consola (**CLI**) para dominar la modularización de funciones, el control de ciclos iterativos y la aplicación de **programación defensiva**. En automatización de pruebas, es crítico que los scripts generadores de datos (*Data-Driven Testing*) validen sus propios parámetros de entrada y manejen excepciones sin interrumpir abruptamente la ejecución de una suite.

> **User Story:** *"Como **Usuario / Desarrollador QA**, quiero **generar dinámicamente tablas de multiplicar indicando una base y un límite numérico con validación de errores en tiempo real**, para **obtener resultados exactos en consola y ejecutar múltiples cálculos consecutivos sin caídas del sistema**."*

---

## 🏗️ Arquitectura Modular del Sistema

El diseño sigue el principio de **Responsabilidad Única (SRP)** dividiendo la lógica en dos funciones independientes y un punto de entrada seguro:

| Componente / Función | Firma Técnica | Responsabilidad en el Sistema |
| :--- | :--- | :--- |
| **Motor de Cálculo** | `generar_tabla(numero: int, limite: int) -> None` | Recibe parámetros tipados y ejecuta un bucle `for` con `range(1, limite + 1)` para calcular e imprimir el producto exacto. |
| **Orquestador CLI** | `iniciar_generador() -> None` | Controla el ciclo continuo `while True`, captura datos del usuario, filtra entradas inválidas y gestiona la salida segura (`break`). |
| **Entry Point** | `if __name__ == "__main__":` | Garantiza que el programa principal solo se ejecute de forma directa y permite importar `generar_tabla` en futuros tests unitarios (`Pytest`). |

---

## 🛡️ Controles de Calidad y Programación Defensiva (Mentalidad QA)

Aplicando técnicas de **Análisis de Valores Límite (BVA)** y **Partición de Equivalencia (ECP)** directamente en el código:

* **Manejo de Excepciones (`try-except ValueError`):** Intercepta caracteres alfabéticos, símbolos o campos vacíos ingresados por el usuario, evitando el colapso del programa y solicitando un reintento limpio.
* **Validación de Fronteras (`limite <= 0`):** Bloquea límites negativos o iguales a cero que generarían rangos vacíos, asegurando que el cálculo siempre parta de un dominio positivo válido (`>= 1`).
* **Normalización de Entradas (`.strip().lower()`):** Sanitiza la respuesta de continuidad (`s/n`) eliminando espacios accidentales y aceptando tanto mayúsculas como minúsculas antes de evaluar la sentencia `break`.

---

## 📂 Artefactos Relacionados
`05-python-multiplication-generator.md` — Especificación de arquitectura modular, tipado estático y controles de calidad.
* 🐍 **[Código Fuente Ejecutable (`generador_tablas.py`)](./generador_tablas.py)**
