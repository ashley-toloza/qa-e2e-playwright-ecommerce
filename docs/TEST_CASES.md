# Matriz de Casos de Prueba — SauceDemo E2E

Total de casos automatizados: **15** (9 de Autenticación + 4 de Ordenamiento + 2 de Checkout).

---

## 1. Módulo de Autenticación (`tests/test_login.py` — Data-Driven CSV)

| ID | Título | Precondición | Datos de Entrada | Resultado Esperado | Tipo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `TC_LOGIN_01` | Login exitoso usuario estándar | Estar en `/`. | `standard_user` / `secret_sauce` | Redirige a `/inventory.html` y muestra título `Products`. | Positivo |
| `TC_LOGIN_02` | Bloqueo a usuario inhabilitado | Estar en `/`. | `locked_out_user` / `secret_sauce` | Muestra error indicando que el usuario está bloqueado (`locked out`). | Negativo |
| `TC_LOGIN_03` | Login con usuario de defectos UI | Estar en `/`. | `problem_user` / `secret_sauce` | Permite ingresar a `Products` (defectos documentados en `BUG_REPORT.md`). | Positivo / Especial |
| `TC_LOGIN_04` | Login con usuario de errores funcionales | Estar en `/`. | `error_user` / `secret_sauce` | Permite ingresar a `Products` (defectos documentados en `BUG_REPORT.md`). | Positivo / Especial |
| `TC_LOGIN_05` | Rechazo de usuario inexistente | Estar en `/`. | `invalid_user` / `secret_sauce` | Muestra mensaje de error de autenticación y no redirige. | Negativo |
| `TC_LOGIN_06` | Rechazo de contraseña incorrecta | Estar en `/`. | `standard_user` / `wrong_pass` | Muestra mensaje de error de autenticación y no redirige. | Negativo |
| `TC_LOGIN_07` | Validación de campo usuario vacío | Estar en `/`. | `""` / `secret_sauce` | Muestra mensaje de error por campo requerido. | Edge Case |
| `TC_LOGIN_08` | Validación de campo contraseña vacío | Estar en `/`. | `standard_user` / `""` | Muestra mensaje de error por campo requerido. | Edge Case |
| `TC_LOGIN_09` | Intento básico de inyección SQL | Estar en `/`. | `' OR '1'='1` / `secret_sauce` | Rechaza el acceso y muestra mensaje de error sin romper la UI. | Seguridad / Edge |

---

## 2. Módulo de Catálogo y Ordenamiento (`tests/test_catalog_sorting.py`)

| ID | Título | Precondición | Acción | Resultado Esperado | Tipo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `TC_SORT_01` | Ordenar por precio menor a mayor | Login como `standard_user`. | Seleccionar `Price (low to high)` (`lohi`). | Lista de precios coincide estrictamente con `sorted(prices)`. | Funcional |
| `TC_SORT_02` | Ordenar por precio mayor a menor | Login como `standard_user`. | Seleccionar `Price (high to low)` (`hilo`). | Lista de precios coincide estrictamente con `sorted(prices, reverse=True)`. | Funcional |
| `TC_SORT_03` | Ordenar por nombre A → Z | Login como `standard_user`. | Seleccionar `Name (A to Z)` (`az`). | Lista de nombres coincide con orden alfabético ascendente. | Funcional |
| `TC_SORT_04` | Ordenar por nombre Z → A | Login como `standard_user`. | Seleccionar `Name (Z to A)` (`za`). | Lista de nombres coincide con orden alfabético descendente. | Funcional |

---

## 3. Módulo de Carrito y Checkout (`tests/test_checkout_e2e.py`)

| ID | Título | Precondición | Pasos Principales (Gherkin Resumido) | Resultado Esperado | Marcador |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `TC_CHK_01` | Compra E2E y validación matemática | Login como `standard_user`. | **Given** 2 productos en el carrito **When** completa formulario (`Ashley`, `Toloza`, `8320000`) y avanza al resumen **Then** valida `round(Subtotal + Tax, 2) == round(Total, 2)` y finaliza compra. | Confirmación contiene `Thank you for your order`. | `@smoke`, `@regression` |
| `TC_CHK_02` | Bloqueo de checkout con campos vacíos | Login y 1 producto en carrito. | **Given** está en Checkout Step 1 **When** hace clic en `Continue` sin completar datos **Then** el sistema detiene el flujo. | Muestra error `First Name is required`. | `@regression` |
