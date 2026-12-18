# Plan de Pruebas (Test Plan) — SauceDemo E2E Automation

## 1. Información General
* **Proyecto:** `qa-e2e-playwright-ecommerce`
* **Sistema Bajo Prueba (SUT):** [SauceDemo](https://www.saucedemo.com)
* **Responsable QA:** Ashley Toloza
* **Versión del Plan:** 1.0
* **Herramientas:** Playwright, Python 3.12, Pytest, Pandas, GitHub Actions

## 2. Objetivo
Asegurar la calidad funcional y matemática de los flujos críticos de un comercio electrónico (autenticación, navegación/ordenamiento de catálogo, carrito y checkout) mediante una suite automatizada End-to-End (E2E) basada en el patrón **Page Object Model (POM)** y pruebas **Data-Driven**.

## 3. Alcance
### En alcance (In-Scope)
* Autenticación con usuarios válidos, bloqueados, con defectos conocidos, credenciales erróneas, campos vacíos e intento básico de inyección SQL.
* Ordenamiento del catálogo por precio (menor a mayor, mayor a menor) y por nombre (A-Z, Z-A).
* Flujo completo de checkout: selección de productos, contador de carrito, formulario de cliente, cálculo matemático de `Subtotal + Tax == Total` y confirmación de orden.
* Bloqueo de checkout ante campos obligatorios vacíos.
* Captura automática de evidencia forense ante fallos (screenshots, `trace.zip` y videos).

### Fuera de alcance (Out-of-Scope)
* Pruebas de carga, estrés o rendimiento.
* Pruebas de pasarela de pago real (el SUT simula el pago).
* Pruebas en dispositivos móviles nativos (iOS/Android).

## 4. Estrategia de Pruebas
* **Arquitectura:** Page Object Model (`pages/`) desacoplado de los casos de prueba (`tests/`).
* **Data-Driven Testing:** Parametrización dinámica de credenciales desde `data/test_users.csv` usando `pandas`.
* **Marcadores de ejecución:**
  * `@smoke`: Flujo crítico de compra E2E.
  * `@regression`: Suite completa (15 casos automatizados).
* **Integración Continua (CI/CD):** Ejecución automática en GitHub Actions (`.github/workflows/ci.yml`) en cada `push` y `pull_request` a `main`.

## 5. Entorno y Requisitos
* **Sistema Operativo:** Ubuntu (CI) / Windows 10/11 (local)
* **Navegador:** Chromium (headless en CI)
* **Resolución de Viewport:** `1280 x 720`
* **Dependencias:** Definidas en `requirements.txt`.

## 6. Riesgos y Mitigaciones
| Riesgo | Impacto | Mitigación |
| :--- | :--- | :--- |
| Cambios en selectores del sitio público | Alto | Uso de selectores resilientes `[data-test='...']` centralizados en POM. |
| Inestabilidad de red hacia SauceDemo | Medio | Esperas explícitas (`wait_for`) en `BasePage` antes de interactuar. |
| Falsos positivos/negativos por redondeo decimal | Medio | Redondeo controlado a 2 decimales (`round(..., 2)`) en aserciones de totales. |

## 7. Criterios de Entrada y Salida
* **Criterios de Entrada:** Dependencias instaladas, Chromium disponible y acceso HTTP al SUT.
* **Criterios de Salida:** 100% de los casos de la suite `@smoke` y `@regression` ejecutados en verde en CI, con reporte HTML (`reports/report.html`) publicado como artefacto.
