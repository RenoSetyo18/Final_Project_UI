import allure
from playwright.sync_api import expect
from pages.base_page import BasePage
from locators.locators import HomeLocators, LoginLocators


class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    @allure.step("Klik menu Signup / Login")
    def click_button_login_member(self):
        self.click(HomeLocators.button_signup_login)

    @allure.step("Masukkan email: {email}")
    def fill_email(self, email: str):
        self.fill(LoginLocators.input_email, email)

    @allure.step("Masukkan password")
    def fill_password(self, password: str):
        self.fill(LoginLocators.input_password, password)

    @allure.step("Klik tombol Login")
    def click_button_login(self):
        self.click(LoginLocators.button_login)

    @allure.step("Ambil elemen status Logged in as")
    def validate_logged_in(self):
        return self.page.locator(HomeLocators.logged_in_text)

    @allure.step("Ambil elemen pesan error login")
    def error_message(self):
        return self.page.locator(LoginLocators.error_message)

    @allure.step("Verifikasi validasi HTML5 field wajib diisi")
    def verify_required_validation(self):
        msg = self.page.locator(LoginLocators.input_email).evaluate("el => el.validationMessage")
        assert msg != "", "Expected HTML5 validation message when email is empty"

    @allure.step("Login dengan retry saat situs sedang heavy load")
    def login_with_credentials(self, email: str, password: str, expected_name: str):
        for attempt in range(3):
            self.open_url("https://www.automationexercise.com/login")
            if self.page.get_by_text("This website is under heavy load", exact=False).count() > 0:
                continue

            self.fill_email(email)
            self.fill_password(password)
            self.click_button_login()

            if self.page.get_by_text("This website is under heavy load", exact=False).count() == 0:
                expect(self.validate_logged_in()).to_contain_text(expected_name)
                return

            self.page.wait_for_timeout(3000)

        raise AssertionError("Login tidak berhasil setelah 3 percobaan karena situs sedang heavy load")
