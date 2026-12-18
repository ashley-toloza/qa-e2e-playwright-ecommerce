from pathlib import Path
from typing import Generator

import pytest
from playwright.sync_api import BrowserContext, Page


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args: dict) -> dict:
    """Configura viewport y grabacion de video en el contexto de Playwright."""
    videos_dir = Path("reports/videos")
    videos_dir.mkdir(parents=True, exist_ok=True)
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
        "record_video_dir": str(videos_dir),
    }


@pytest.fixture
def context(context: BrowserContext) -> Generator[BrowserContext, None, None]:
    """Activa tracing para forense ante fallos."""
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    yield context


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo) -> Generator[None, None, None]:
    """Guarda resultado de cada test para decidir si capturar evidencia en teardown."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(autouse=True)
def capture_evidence_on_failure(
    request: pytest.FixtureRequest, page: Page, context: BrowserContext
) -> Generator[None, None, None]:
    """Si un test falla, guarda screenshot y trace.zip en reports/."""
    yield
    rep_call = getattr(request.node, "rep_call", None)
    if rep_call and rep_call.failed:
        screenshots_dir = Path("reports/screenshots")
        traces_dir = Path("reports/traces")
        screenshots_dir.mkdir(parents=True, exist_ok=True)
        traces_dir.mkdir(parents=True, exist_ok=True)

        test_name = request.node.name
        page.screenshot(path=str(screenshots_dir / f"{test_name}.png"), full_page=True)
        context.tracing.stop(path=str(traces_dir / f"{test_name}_trace.zip"))
    else:
        context.tracing.stop()
