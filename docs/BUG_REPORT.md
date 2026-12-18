# Reporte de Defectos (Bug Report) — SauceDemo

Registro de 3 defectos reales detectados durante la ejecución exploratoria y automatizada sobre [SauceDemo](https://www.saucedemo.com) utilizando los perfiles especiales `problem_user` y `error_user`.

---

## BUG-001: Imágenes de catálogo duplicadas / incorrectas para `problem_user`
* **Severidad:** Media
* **Prioridad:** Media
* **Estado:** Abierto
* **Entorno:** Chrome / Chromium (Desktop `1280x720`), SauceDemo v2
* **Usuario afectado:** `problem_user` / `secret_sauce`
* **Módulo:** Catálogo (`inventory.html`)

### Pasos para reproducir
1. Navegar a `https://www.saucedemo.com`.
2. Iniciar sesión con `problem_user` y `secret_sauce`.
3. Inspeccionar las imágenes de todos los productos mostrados en la grilla.

### Resultado esperado
Cada producto debe mostrar su imagen correspondiente según el nombre y descripción del artículo (ej. mochila para *Sauce Labs Backpack*, luz para bicicleta para *Sauce Labs Bike Light*).

### Resultado actual
Todos los productos muestran exactamente la misma imagen incorrecta (foto de un perro, recurso `sl-404.168b1cce.jpg`), impidiendo al usuario identificar visualmente los artículos.

---

## BUG-002: Filtro de ordenamiento no aplica cambios para `problem_user`
* **Severidad:** Alta
* **Prioridad:** Media
* **Estado:** Abierto
* **Entorno:** Chrome / Chromium (Desktop `1280x720`), SauceDemo v2
* **Usuario afectado:** `problem_user` / `secret_sauce`
* **Módulo:** Catálogo / Ordenamiento (`inventory.html`)

### Pasos para reproducir
1. Iniciar sesión con `problem_user` y `secret_sauce`.
2. En el selector de ordenamiento (`product-sort-container`), elegir **`Price (low to high)`** o **`Name (Z to A)`**.
3. Observar el orden de los productos y sus precios en pantalla.

### Resultado esperado
El catálogo debe reordenar dinámicamente los productos según el criterio seleccionado (ascendente/descendente por precio o alfabético).

### Resultado actual
El selector cambia visualmente, pero la grilla de productos permanece congelada en el orden inicial por defecto (`A to Z`).

---

## BUG-003: Botón "Finish" bloqueado / no completa la orden para `error_user`
* **Severidad:** Crítica
* **Prioridad:** Alta
* **Estado:** Abierto
* **Entorno:** Chrome / Chromium (Desktop `1280x720`), SauceDemo v2
* **Usuario afectado:** `error_user` / `secret_sauce`
* **Módulo:** Checkout — Resumen (`checkout-step-two.html`)

### Pasos para reproducir
1. Iniciar sesión con `error_user` y `secret_sauce`.
2. Agregar un producto (ej. *Sauce Labs Backpack*) al carrito.
3. Ir al carrito, presionar **Checkout**, completar los datos del cliente y presionar **Continue**.
4. En la pantalla *Checkout: Overview*, hacer clic en **Finish**.

### Resultado esperado
El sistema debe finalizar la transacción y redirigir a `checkout-complete.html` mostrando el mensaje `Thank you for your order!`.

### Resultado actual
El botón **Finish** no responde ni redirige a la confirmación de compra, dejando al usuario atrapado en la pantalla de resumen e impidiendo completar la venta.
