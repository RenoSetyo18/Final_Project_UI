import allure
from playwright.sync_api import expect
from pages.login_pages import LoginPage
from data.data import LOGIN_DATA
from utils.config import URL_PROD


@allure.epic("Final Project UI - Automation Exercise")
@allure.feature("Login")
class TestLogin:

    @allure.story("Positive Test")
    @allure.title("UI_001: Login menggunakan email dan password valid")
    def test_login_using_valid_data(self, page, ensure_test_user):
        login_page = LoginPage(page)
        login_page.login_with_credentials(
            ensure_test_user["email"],
            ensure_test_user["password"],
            ensure_test_user["name"],
        )

    @allure.story("Negative Test")
    @allure.title("UI_002: Login menggunakan email valid dan password salah")
    def test_login_using_valid_email_invalid_password(self, page, ensure_test_user):
        login_page = LoginPage(page)
        login_page.open_url(URL_PROD)
        login_page.click_button_login_member()
        login_page.fill_email(ensure_test_user["email"])
        login_page.fill_password(LOGIN_DATA["valid_email_invalid_password"]["password"])
        login_page.click_button_login()
        expect(login_page.error_message()).to_have_text(
            LOGIN_DATA["valid_email_invalid_password"]["error_message"]
        )

    @allure.story("Negative Test")
    @allure.title("UI_003: Login menggunakan email yang tidak terdaftar")
    def test_login_using_unregistered_email(self, page):
        login_page = LoginPage(page)
        login_page.open_url(URL_PROD)
        login_page.click_button_login_member()
        login_page.fill_email(LOGIN_DATA["unregistered_email"]["email"])
        login_page.fill_password(LOGIN_DATA["unregistered_email"]["password"])
        login_page.click_button_login()
        expect(login_page.error_message()).to_have_text(
            LOGIN_DATA["unregistered_email"]["error_message"]
        )

    @allure.story("Negative Test")
    @allure.title("UI_004: Login dengan email dan password kosong")
    def test_login_using_empty_credentials(self, page):
        login_page = LoginPage(page)
        login_page.open_url(URL_PROD)
        login_page.click_button_login_member()
        login_page.fill_email(LOGIN_DATA["empty_credentials"]["email"])
        login_page.fill_password(LOGIN_DATA["empty_credentials"]["password"])
        login_page.click_button_login()
        login_page.verify_required_validation()
