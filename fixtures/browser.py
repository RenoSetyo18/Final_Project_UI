import pytest
import allure
from playwright.sync_api import sync_playwright
from utils.config import HEADLESS, SLOW_MO, DEFAULT_TIMEOUT


@pytest.fixture
def page(request):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS, slow_mo=SLOW_MO)
        context = browser.new_context(viewport={"width": 1366, "height": 768})
        context.set_default_timeout(DEFAULT_TIMEOUT)
        page = context.new_page()

        yield page

        # Lampirkan screenshot otomatis ke Allure jika test gagal
        if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
            allure.attach(
                page.screenshot(full_page=True),
                name=f"failed_{request.node.name}",
                attachment_type=allure.attachment_type.PNG,
            )

        context.close()
        browser.close()
