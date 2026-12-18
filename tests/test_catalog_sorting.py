import pytest
from playwright.sync_api import Page

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.regression
@pytest.mark.parametrize(
    "sort_option,reverse",
    [
        ("lohi", False),  # Precio menor a mayor
        ("hilo", True),   # Precio mayor a menor
    ],
)
def test_sort_products_by_price(page: Page, sort_option: str, reverse: bool) -> None:
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    assert inventory_page.is_loaded()

    inventory_page.sort_by(sort_option)
    prices = inventory_page.get_all_prices()

    expected_prices = sorted(prices, reverse=reverse)
    assert prices == expected_prices, (
        f"El ordenamiento '{sort_option}' no coincide. "
        f"Obtenido: {prices} | Esperado: {expected_prices}"
    )


@pytest.mark.regression
@pytest.mark.parametrize(
    "sort_option,reverse",
    [
        ("az", False),  # Nombre A -> Z
        ("za", True),   # Nombre Z -> A
    ],
)
def test_sort_products_by_name(page: Page, sort_option: str, reverse: bool) -> None:
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    assert inventory_page.is_loaded()

    inventory_page.sort_by(sort_option)
    names = inventory_page.get_all_names()

    expected_names = sorted(names, reverse=reverse)
    assert names == expected_names, (
        f"El ordenamiento '{sort_option}' no coincide. "
        f"Obtenido: {names} | Esperado: {expected_names}"
    )
