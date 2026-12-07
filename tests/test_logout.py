import allure
from playwright.sync_api import expect
from pages.logout_pages import LogoutPage
from utils.config import URL_PROD


@allure.epic("Final Project UI - Automation Exercise")
@allure.feature("Logout")
class TestLogout:

    @allure.story("Positive Test")
    @allure.title("UI_008: Logout setelah berhasil login menggunakan fixture login")
    def test_logout_success(self, login):
        logout = LogoutPage(login)
        logout.click_button_logout()
        expect(logout.button_signup_login()).to_be_visible()
        assert "/login" in login.url

    @allure.story("Negative Test")
    @allure.title("UI_009: Akses URL /logout tanpa sesi login aktif")
    def test_access_logout_without_login(self, page):
        logout = LogoutPage(page)
        logout.open_url(URL_PROD)
        expect(logout.button_signup_login()).to_be_visible()

        logout.open_url(f"{URL_PROD}logout")
        page_text = page.locator("body").inner_text()
        assert "Logged in as" not in page_text

        if "KeyError" not in page_text:
            expect(logout.button_signup_login()).to_be_visible()
            assert "/login" in page.url

    @allure.story("Negative Test")
    @allure.title("UI_010: Tombol Back browser setelah logout tidak memulihkan sesi")
    def test_browser_back_after_logout(self, login):
        logout = LogoutPage(login)
        logout.click_button_logout()
        expect(logout.button_signup_login()).to_be_visible()
        login.go_back()
        login.reload()
        expect(logout.button_signup_login()).to_be_visible()
