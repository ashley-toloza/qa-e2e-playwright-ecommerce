from pathlib import Path
from playwright.sync_api import Locator, Page


class BasePage:
    def __init__(self, page: Page, base_url: str = "https://www.saucedemo.com") -> None:
        self.page = page
        self.base_url = base_url

    def goto(self, path: str = "") -> None:
        url = f"{self.base_url.rstrip('/')}/{path.lstrip('/')}" if path else self.base_url
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self, locator: Locator) -> None:
        locator.wait_for(state="visible")
        locator.click()

    def fill(self, locator: Locator, value: str) -> None:
        locator.wait_for(state="visible")
        locator.fill(value)

    def get_text(self, locator: Locator) -> str:
        locator.wait_for(state="visible")
        return locator.inner_text().strip()

    def take_screenshot(self, name: str, folder: str = "reports/screenshots") -> Path:
        target_dir = Path(folder)
        target_dir.mkdir(parents=True, exist_ok=True)
        path = target_dir / f"{name}.png"
        self.page.screenshot(path=str(path), full_page=True)
        return path
