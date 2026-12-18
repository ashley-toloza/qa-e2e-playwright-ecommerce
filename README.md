# QA E2E Playwright — SauceDemo Automation Suite

![QA E2E Playwright CI](https://github.com/ashley-toloza/qa-e2e-playwright-ecommerce/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![Playwright](https://img.shields.io/badge/Playwright-Pytest-green)

Suite profesional de automatización de pruebas **End-to-End (E2E)** y funcionales sobre [SauceDemo](https://www.saucedemo.com), construida con **Python, Playwright y Pytest** bajo el patrón arquitectónico **Page Object Model (POM)**.

---

## Arquitectura del Proyecto

```text
qa-e2e-playwright-ecommerce/
├── .github/workflows/ci.yml     # Pipeline CI/CD en GitHub Actions + artefactos HTML
├── data/test_users.csv          # Dataset para pruebas Data-Driven (pandas)
├── docs/
│   ├── TEST_PLAN.md             # Plan de pruebas formal
│   ├── TEST_CASES.md            # Matriz de 15 casos de prueba
│   └── BUG_REPORT.md            # 3 defectos reales documentados (formato Jira)
├── pages/                       # Page Object Model (POM)
│   ├── base_page.py             # Acciones base, esperas explícitas y capturas
│   ├── login_page.py            # Autenticación
│   ├── inventory_page.py        # Catálogo, ordenamiento y carrito
│   └── checkout_page.py         # Flujo de compra y extracción de totales
├── tests/
│   ├── conftest.py              # Fixtures, video y captura de evidencia ante fallos
│   ├── test_login.py            # 9 casos parametrizados desde CSV
│   ├── test_catalog_sorting.py  # Validación lógica de ordenamiento (precio/nombre)
│   └── test_checkout_e2e.py     # Flujo E2E, cálculo Subtotal + Tax == Total y validaciones
├── pytest.ini                   # Marcadores (@smoke, @regression) y reporte HTML
└── requirements.txt             # Dependencias exactas
```

---

## Qué demuestra esta suite

* **Page Object Model (POM):** Separación clara entre selectores/acciones (`pages/`) y lógica de prueba (`tests/`).
* **Data-Driven Testing:** Lectura dinámica de `data/test_users.csv` con `pandas` para ejecutar casos positivos, negativos y de borde sin duplicar código.
* **Validación Lógica y Matemática:** Verificación estricta de ordenamiento de precios/nombres y comprobación de `round(Subtotal + Tax, 2) == round(Total, 2)`.
* **Evidencia Forense ante Fallos:** `tests/conftest.py` captura automáticamente *screenshots* y trazas (`trace.zip`) si un test falla, además de grabar videos de sesión y generar `reports/report.html`.
* **CI/CD Automatizado:** Pipeline en GitHub Actions que instala Python + Chromium, ejecuta toda la suite en cada `push`/`pull_request` y publica la carpeta `reports/` como artefacto descargable.
* **Documentación Corporativa:** `TEST_PLAN.md`, `TEST_CASES.md` y `BUG_REPORT.md` con 3 defectos reales reproducibles en SauceDemo (`problem_user` y `error_user`).

---

## Uso de IA Generativa aplicada a Testing

Durante el diseño de esta suite se utilizaron copilotos de IA como apoyo para:
* Ideación de casos de borde (*edge cases*) y datos sintéticos para `data/test_users.csv`.
* Revisión de selectores resilientes (`[data-test='...']`) para reducir *flakiness*.
* Estructuración de documentación técnica y reportes de defectos bajo estándar profesional.

---

## Cómo ejecutar localmente

```bash
# 1. Clonar el repositorio
git clone [https://github.com/ashley-toloza/qa-e2e-playwright-ecommerce.git](https://github.com/ashley-toloza/qa-e2e-playwright-ecommerce.git)
cd qa-e2e-playwright-ecommerce

# 2. Crear y activar entorno virtual
python -m venv .venv
# Windows (PowerShell): .\.venv\Scripts\Activate.ps1
# Linux / macOS: source .venv/bin/activate

# 3. Instalar dependencias y navegador
pip install -r requirements.txt
playwright install chromium

# 4. Ejecutar toda la suite
pytest

# O solo pruebas de humo (@smoke)
pytest -m smoke
```

El reporte HTML se genera automáticamente en `reports/report.html`.

---

## Cómo adaptarlo a otro sitio web

La arquitectura POM permite reutilizar el motor de ejecución y la evidencia sin reescribir todo el proyecto:

* **URL y entorno:** Ajusta la URL base en `pages/base_page.py` (o parametrizarla por entorno/variable).
* **Selectores y acciones:** Actualiza los localizadores (`[data-test='...']` o equivalentes) y métodos en `pages/login_page.py`, `pages/inventory_page.py` y `pages/checkout_page.py`.
* **Datos de prueba:** Reemplaza las filas de `data/test_users.csv` con cuentas, roles y casos negativos del nuevo sistema.
* **Reglas y aserciones:** Revisa `tests/` para alinear validaciones de negocio, impuestos/totales y marcadores (`@smoke`, `@regression`).

---

## Autor

**Ashley Toloza** — QA Automation / Software Testing
