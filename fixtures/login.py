import pytest
from playwright.sync_api import sync_playwright, expect
from pages.login_pages import LoginPage
from data.data import LOGIN_DATA
from utils.config import URL_PROD


@pytest.fixture(scope="session")
def ensure_test_user():
    """
    Memastikan akun uji terdaftar di Automation Exercise sebelum pengujian berjalan.
    """
    user = LOGIN_DATA["valid_user"]
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(f"{URL_PROD}login", wait_until="domcontentloaded")
        page.fill("input[data-qa='signup-name']", user["name"])
        page.fill("input[data-qa='signup-email']", user["email"])
        page.click("button[data-qa='signup-button']")

        if page.locator("input[data-qa='password']").is_visible(timeout=3000):
            page.check("#id_gender1")
            page.fill("input[data-qa='password']", user["password"])
            page.select_option("#days", "14")
            page.select_option("#months", "8")
            page.select_option("#years", "2004")
            page.fill("input[data-qa='first_name']", "Reno")
            page.fill("input[data-qa='last_name']", "Putro")
            page.fill("input[data-qa='address']", "Surabaya")
            page.select_option("#country", "Singapore")
            page.fill("input[data-qa='state']", "East Java")
            page.fill("input[data-qa='city']", "Surabaya")
            page.fill("input[data-qa='zipcode']", "60243")
            page.fill("input[data-qa='mobile_number']", "08123456789")
            page.click("button[data-qa='create-account']")
        browser.close()
    return user


@pytest.fixture
def login(page, ensure_test_user):
    """
    Fixture login otomatis (sesuai arahan mentor: dipakai oleh test Search dan Logout
    tanpa menulis ulang langkah login di setiap test).
    """
    login_page = LoginPage(page)
    login_page.login_with_credentials(
        ensure_test_user["email"],
        ensure_test_user["password"],
        ensure_test_user["name"],
    )
    return page
