# 🚖 Sprint 8: Arquitectura Base y Health-Check UI — Urban Routes (Selenium + Pytest)

[![GitHub Repo](https://img.shields.io/badge/GitHub-QA--Latam__Python__Automation-181717?style=for-the-badge&logo=github)](https://github.com/Sadoc83/QA-Latam_Python_Automation)
[![Notion Docs](https://img.shields.io/badge/Notion-Documentaci%C3%B3n_UI-000000?style=for-the-badge&logo=notion&logoColor=white)](https://app.notion.com/p/Arquitectura-Base-y-Health-Check-de-Automatizaci-n-UI-Urban-Routes-430ba734c6e280c99302e95466348044?source=copy_link)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://github.com/Sadoc83/QA-Latam_Python_Automation)
[![Pytest](https://img.shields.io/badge/Pytest-Automation-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)](https://github.com/Sadoc83/QA-Latam_Python_Automation)


## 📌 Descripción del Entregable
Construcción del esqueleto escalable de pruebas automatizadas UI para la aplicación **Urban Routes**, aplicando el principio **DRY** y convenciones **PEP 8**, junto con una validación previa de conectividad del entorno (*Health-Check*) antes de ejecutar la suite de 8 escenarios E2E.

* 💻 **Código Fuente (GitHub):** [Sadoc83/QA-Latam_Python_Automation](https://n9.cl/5oe92)
* 📓 **Documentación y Evidencias (Notion):** [Arquitectura Base y Health-Check UI — Urban Routes](https://n9.cl/34vyvx)

----

## 📂 Estructura y Artefactos del Proyecto
Puedes revisar directamente cada módulo en el repositorio dedicado:

* 🧪 **[main.py](https://github.com/Sadoc83/QA-Latam_Python_Automation/blob/main/main.py):** Suite `TestUrbanRoutes`, *hook* inicial `setup_class` y los 8 casos de prueba E2E (`test_set_route` hasta `test_car_search_model_appears`).
* 🗂️ **[data.py](https://github.com/Sadoc83/QA-Latam_Python_Automation/blob/main/data.py):** Centralización de URL y constantes de datos de prueba en `UPPER_CASE`.
* 🛠️ **[helpers.py](https://github.com/Sadoc83/QA-Latam_Python_Automation/blob/main/helpers.py):** Verificación de estado HTTP/SSL (`is_url_reachable`) y captura de códigos SMS vía CDP (`retrieve_phone_code`).
* 📦 **[requirements.txt](https://github.com/Sadoc83/QA-Latam_Python_Automation/blob/main/requirements.txt):** Dependencias aisladas del entorno virtual.

---

## 🛡️ Habilidades Técnicas Aplicadas
* Configuración de entornos virtuales aislados (`.venv`) y control de higiene con `.gitignore`.
* Diseño modular de pruebas bajo estándares **PEP 8** (`snake_case` y `UPPER_CASE`).
* Implementación de pre-condiciones de infraestructura con `@classmethod` en **Pytest**.
