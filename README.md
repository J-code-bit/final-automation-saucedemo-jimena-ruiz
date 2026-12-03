# 🧪 Entrega Final Automation Testing - SauceDemo y API

Proyecto integrador de automatización de pruebas desarrollado en el marco del curso de **Automation QA** de **Talento Tech**, combinando pruebas de interfaz web (**Selenium WebDriver** con patrón **Page Object Model**) y pruebas de API (**`requests`**) sobre **Python** y **Pytest**.

---

## 📋 Descripción de la Entrega Final

El objetivo de esta entrega final es consolidar y ampliar los flujos automatizados de la pre-entrega sobre la plataforma e-commerce [SauceDemo](https://www.saucedemo.com/) e incorporar pruebas automatizadas de API, aplicando el patrón **Page Object Model (POM)**, manejo de datos externos, registro de logs, capturas automáticas ante fallos y reportes HTML.

### 🎯 Módulos y Pruebas Automatizadas

#### 1. Pruebas de UI (Selenium WebDriver + POM)
- **`test_login.py` (Autenticación):**
  - Validación de inicio de sesión exitoso con credenciales válidas (`standard_user`).
  - Validación de alertas y restricciones con usuarios bloqueados (`locked_out_user`), credenciales inválidas y datos parametrizados / fuentes externas (CSV/JSON).
- **`test_inventory.py` (Catálogo / Inventario):**
  - Verificación de redirección correcta a la página de inventario (`/inventory.html`).
  - Validación del título de la página ("Products" / "Swag Labs").
  - Comprobación de visibilidad de productos en el catálogo y visualización del primer producto (nombre y precio).
- **`test_cart.py` y flujos adicionales de UI (Carrito y Checkout):**
  - Interacción para añadir productos al carrito de compras y verificación del incremento en el contador del ícono del carrito.
  - Validación de que los productos seleccionados aparezcan correctamente en el carrito y avance por el flujo de compra / navegación.

#### 2. Pruebas de API (`requests`)
- Validación de endpoints de una API pública cubriendo métodos HTTP (`GET`, `POST`, `DELETE`, etc.).
- Verificación de códigos de estado HTTP, estructura y contenido de las respuestas JSON, y assertions para escenarios de éxito y error.

#### 3. Evidencias, Logging y Reportes
- Registro de pasos clave y depuración mediante **logging**.
- Captura automática de pantalla cuando falla una prueba de UI, con nombre descriptivo que incluye fecha/hora y nombre del test, integrada en el reporte HTML.

---

## 🛠️ Tecnologías y Herramientas Utilizadas

- **Lenguaje:** Python 3.12
- **Automatización Web (UI):** Selenium WebDriver (Page Object Model)
- **Pruebas de API:** Requests
- **Framework de Testing:** Pytest
- **Reportes y Evidencias:** Pytest-HTML, capturas automáticas en fallos y logging
- **Control de Versiones:** Git y GitHub

---

## 📂 Estructura del Proyecto

```text
final-automation-saucedemo-jimena-ruiz/
├── data/                   # Datos de prueba externos (CSV / JSON)
├── logs/                   # Registros de ejecución (logs)
├── pages/                  # Clases del patrón Page Object Model (locators y acciones)
├── reports/                # Reportes HTML generados y capturas de pantalla en fallos
│   └── reporte.html
├── tests/                  # Casos de prueba automatizados (UI y API)
│   ├── test_login.py
│   ├── test_inventory.py
│   └── test_cart.py
├── utils/                  # Funciones auxiliares, helpers, logging y gestión de capturas
├── conftest.py             # Fixtures y hooks de Pytest (setup/teardown/screenshots)
├── pytest.ini              # Configuración de argumentos por defecto para Pytest
├── requirements.txt      # Listado de dependencias del proyecto
└── README.md               # Documentación del proyecto

```

---

## ⚙️ Instalación y Configuración

### 1. Clonar el repositorio
git clone https://github.com/J-code-bit/final-automation-saucedemo-jimena-ruiz.git
cd final-automation-saucedemo-jimena-ruiz

### 2. Instalar las dependencias necesarias
* Asegúrate de tener instalado Python en tu equipo.
* Ejecuta el comando para instalar las librerías automáticamente mediante el archivo de requerimientos:
  `pip install -r requirements.txt`
* O bien, instala las librerías de forma manual ejecutando:
  pip install selenium requests pytest pytest-html

---

## 🚀 Ejecución de las Pruebas y Reportes

* Para ejecutar todas las pruebas y generar automáticamente el reporte HTML de resultados, utiliza el comando:
pytest -v --html=reports/reporte.html --self-contained-html

* También puedes ejecutar pruebas de forma focalizada (por archivo o carpeta):pytest -v tests/

* Una vez finalizada la ejecución, puedes visualizar el informe detallado abriendo el siguiente archivo en tu navegador:reports/reporte.html

* En el reporte HTML podrás revisar el estado de cada prueba (Passed / Failed), su duración, los detalles del fallo y las capturas de pantalla adjuntas en caso de error, además de consultar los registros en logs/.

---

## 👩‍💻 Autora

* **Jimena Ruiz** — Curso de Automation QA (Talento Tech)