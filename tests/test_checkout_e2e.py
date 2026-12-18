import pytest
from playwright.sync_api import Page

from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.smoke
@pytest.mark.regression
def test_complete_checkout_e2e_and_totals(page: Page) -> None:
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    checkout_page = CheckoutPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    assert inventory_page.is_loaded()

    # Agregar 2 productos al carrito
    inventory_page.add_item_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.add_item_to_cart_by_name("Sauce Labs Bike Light")
    assert inventory_page.get_cart_count() == 2

    inventory_page.go_to_cart()
    checkout_page.start_checkout()
    checkout_page.fill_customer_info("Ashley", "Toloza", "8320000")
    checkout_page.continue_to_overview()

    subtotal = checkout_page.get_subtotal()
    tax = checkout_page.get_tax()
    total = checkout_page.get_total()

    # Validacion matematica exacta (tolerancia de redondeo a 2 decimales)
    assert round(subtotal + tax, 2) == round(total, 2), (
        f"Error matematico en checkout: {subtotal} + {tax} != {total}"
    )

    checkout_page.finish_order()
    assert "thank you for your order" in checkout_page.get_confirmation_message().lower()


@pytest.mark.regression
def test_checkout_blocks_empty_customer_fields(page: Page) -> None:
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    checkout_page = CheckoutPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_item_to_cart_by_name("Sauce Labs Backpack")
    inventory_page.go_to_cart()
    checkout_page.start_checkout()

    # Intentar continuar sin llenar nombre, apellido ni codigo postal
    checkout_page.continue_to_overview()
    error_text = checkout_page.get_error_text().lower()
    assert "first name is required" in error_text
