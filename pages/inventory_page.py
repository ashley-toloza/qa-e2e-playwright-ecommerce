from playwright.sync_api import Page

from pages.base_page import BasePage


class InventoryPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.title = page.locator(".title")
        self.sort_select = page.locator("[data-test='product-sort-container']")
        self.inventory_items = page.locator(".inventory_item")
        self.item_prices = page.locator(".inventory_item_price")
        self.item_names = page.locator(".inventory_item_name")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")

    def is_loaded(self) -> bool:
        return self.title.is_visible() and self.get_text(self.title) == "Products"

    def sort_by(self, value: str) -> None:
        """Valores validos en SauceDemo: az, za, lohi, hilo."""
        self.sort_select.wait_for(state="visible")
        self.sort_select.select_option(value)

    def get_all_prices(self) -> list[float]:
        raw_prices = self.item_prices.all_inner_texts()
        return [float(price.replace("$", "").strip()) for price in raw_prices]

    def get_all_names(self) -> list[str]:
        return [name.strip() for name in self.item_names.all_inner_texts()]

    def add_item_to_cart_by_name(self, product_name: str) -> None:
        item = self.inventory_items.filter(has_text=product_name)
        button = item.locator("button")
        self.click(button)

    def get_cart_count(self) -> int:
        if self.cart_badge.is_visible():
            return int(self.get_text(self.cart_badge))
        return 0

    def go_to_cart(self) -> None:
        self.click(self.cart_link)
