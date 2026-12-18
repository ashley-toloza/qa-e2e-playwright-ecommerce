from playwright.sync_api import Page

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        # Carrito
        self.checkout_button = page.locator("[data-test='checkout']")
        # Paso 1: Informacion del cliente
        self.first_name_input = page.locator("[data-test='firstName']")
        self.last_name_input = page.locator("[data-test='lastName']")
        self.postal_code_input = page.locator("[data-test='postalCode']")
        self.continue_button = page.locator("[data-test='continue']")
        self.error_message = page.locator("[data-test='error']")
        # Paso 2: Resumen
        self.subtotal_label = page.locator(".summary_subtotal_label")
        self.tax_label = page.locator(".summary_tax_label")
        self.total_label = page.locator(".summary_total_label")
        self.finish_button = page.locator("[data-test='finish']")
        # Paso 3: Confirmacion
        self.complete_header = page.locator(".complete-header")

    def start_checkout(self) -> None:
        self.click(self.checkout_button)

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.fill(self.first_name_input, first_name)
        self.fill(self.last_name_input, last_name)
        self.fill(self.postal_code_input, postal_code)

    def continue_to_overview(self) -> None:
        self.click(self.continue_button)

    def get_error_text(self) -> str:
        return self.get_text(self.error_message)

    @staticmethod
    def _extract_amount(text: str) -> float:
        return float(text.split("$")[-1].strip())

    def get_subtotal(self) -> float:
        return self._extract_amount(self.get_text(self.subtotal_label))

    def get_tax(self) -> float:
        return self._extract_amount(self.get_text(self.tax_label))

    def get_total(self) -> float:
        return self._extract_amount(self.get_text(self.total_label))

    def finish_order(self) -> None:
        self.click(self.finish_button)

    def get_confirmation_message(self) -> str:
        return self.get_text(self.complete_header)
