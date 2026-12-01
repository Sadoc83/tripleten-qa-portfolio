# 🔍 Analizador Léxico y Estructural de Cadenas de Texto (CLI en Python)

* 📓 **Portafolio Visual:** [` Notion · Portafolio de Sadoc Guevara ↗ `](https://n9.cl/7yuurr)
* 💼 **LinkedIn:** [` LinkedIn · Izanami Sadoc Guevara ↗ `](https://n9.cl/nc2s11)
* 📧 **Correo:** [` izanamisadoc@gmail.com ↗ `](mailto:izanamisadoc@gmail.com)


## 🎫 Contexto Técnico e Historia de Usuario

**Motivo de la Solución:**
En automatización de pruebas (*QA Automation*) y validación de datos, gran parte del trabajo consiste en parsear respuestas de texto, limpiar *logs*, validar longitudes mínimas de campos de formulario y transformar cadenas (*sluggifying* o normalización de mayúsculas/minúsculas). Desarrollé esta herramienta en consola (**CLI**) para auditar y transformar enunciados de texto aplicando métodos nativos de manipulación de *strings*, slicing y controles de validación de fronteras.

> **User Story:** *"Como **Analista de Calidad / Desarrollador**, quiero **ingresar un bloque de texto de al menos 10 palabras y obtener un reporte estructurado con sus métricas léxicas (caracteres, vocales, conteo de palabras) y transformaciones de formato**, para **auditar la integridad de cadenas de entrada y verificar reglas de procesamiento de texto**."*

---

## ⚙️ Arquitectura de Procesamiento y Métodos de String

| Operación / Métrica | Implementación en Python | Justificación Técnica (Enfoque QA) |
| :--- | :--- | :--- |
| **Longitud Bruta vs. Pura** | `len(msg)` vs. `len(msg.replace(" ", ""))` | Permite diferenciar el peso total del *payload* frente a los caracteres útiles sin espacios en blanco. |
| **Normalización y Conteo** | `msg.lower().count(...)` | Evita falsos negativos por sensibilidad a mayúsculas (*Case Sensitivity*) e incluye vocales acentuadas. |
| **Tokenización Segura** | `palabras = msg.split()` | Divide por cualquier espacio en blanco consecutivo, evitando el bug de contar espacios dobles como palabras vacías. |
| **Slicing y Reconstrucción** | `" ".join(palabras[1:])` | Elimina de forma segura el primer elemento mediante rebanado de listas (`[1:]`) sin fallar si hay espacios iniciales. |
| **Formateo y Espejo** | `"-".join(palabras)` y `msg.swapcase()` | Genera cadenas tipo *slug* limpias y valida la inversión binaria de capitalización en caracteres ASCII/Unicode. |

---

## 🛡️ Enfoque de Calidad: Comparativa de Algoritmos (Mentalidad QA)

Durante el desarrollo y revisión del código se contrastaron dos enfoques para resolver el conteo y recorte de palabras, seleccionando el más resistente a datos sucios (*Edge Cases*):

* **Conteo de Palabras (`len(mensaje.split())` vs. `mensaje.count(" ") + 1`):**
  * *Riesgo detectado:* Contar espacios y sumar `1` falla si el usuario ingresa una cadena vacía (devuelve `1` en lugar de `0`) o si teclea dobles espacios entre palabras (`"hola  mundo"` devolvería `3` palabras).
  * *Solución aplicada:* `.split()` sin argumentos colapsa automáticamente espacios múltiples y descarta espacios iniciales/finales, garantizando un conteo exacto.
* **Validación de Frontera (BVA):** Se implementó un control previo (`len(palabras) < 10`) que rechaza entradas cortas antes de ejecutar el motor de análisis.

---

## 🧪 Matriz de Casos de Prueba Validados

| ID | Escenario de Prueba | Dato de Entrada | Resultado Esperado | Estado |
| :--- | :--- | :--- | :--- | :---: |
| **TC-01** | Texto válido estándar (12 palabras) | `"El siguiente mensaje es una prueba de contexto en un entorno seguro"` | `67` chars totales, `56` sin espacios, `27` vocales, `12` palabras y transformaciones exactas. | ✅ Pass |
| **TC-02** | Valor límite inferior (`9` palabras) | `"Esta frase corta solo tiene nueve palabras en total"` | Alerta de validación (`⚠️`) y solicitud de reingreso sin ejecutar reporte. | ✅ Pass |
| **TC-03** | Espacios múltiples y mayúsculas mixtas | `"  HOLA   mundo  DE  qa  ..."` (`>= 10` palabras) | `.split()` ignora espacios extra; `.swapcase()` invierte `"hola MUNDO de QA"`. | ✅ Pass |

---

## 📂 Artefactos Relacionados
`11-python-text-analyzer.md` — Especificación de procesamiento léxico, comparativa de algoritmos y matriz de pruebas.
* 🐍 **[Script Productivo con Validación de Fronteras (`analizador_texto.py`)](./analizador_texto.py)**
* 📓 **[Cuaderno Exploratorio Original (`text-analyzer-python-1c.ipynb`)](./text-analyzer-python-1c.ipynb)**
