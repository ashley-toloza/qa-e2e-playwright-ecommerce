from pathlib import Path

import pandas as pd
import pytest
from playwright.sync_api import Page

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

CSV_PATH = Path(__file__).parent.parent / "data" / "test_users.csv"


def load_login_cases() -> list[tuple[str, str, str, str, str]]:
    df = pd.read_csv(CSV_PATH, keep_default_na=False)
    return [
        (
            row["case_id"],
            row["username"],
            row["password"],
            row["expected_result"],
            row["notes"],
        )
        for _, row in df.iterrows()
    ]


@pytest.mark.regression
@pytest.mark.parametrize(
    "case_id,username,password,expected_result,notes",
    load_login_cases(),
    ids=lambda val: str(val) if str(val).startswith("TC_") else "",
)
def test_login_data_driven(
    page: Page,
    case_id: str,
    username: str,
    password: str,
    expected_result: str,
    notes: str,
) -> None:
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open()
    login_page.login(username, password)

    if expected_result == "success":
        assert inventory_page.is_loaded(), (
            f"[{case_id}] Se esperaba login exitoso ({notes}), pero no cargo Products."
        )
    elif expected_result == "locked":
        assert login_page.is_error_visible(), f"[{case_id}] Falto mensaje de bloqueo."
        assert "locked out" in login_page.get_error_text().lower(), (
            f"[{case_id}] Mensaje inesperado para usuario bloqueado."
        )
    elif expected_result == "error":
        assert login_page.is_error_visible(), (
            f"[{case_id}] Se esperaba error de autenticacion ({notes})."
        )
        assert len(login_page.get_error_text()) > 0
    else:
        pytest.fail(f"[{case_id}] Valor expected_result no reconocido: {expected_result}")
