import allure
from pages.base_page import BasePage
from locators.locators import HomeLocators


class LogoutPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    @allure.step("Klik tombol Logout")
    def click_button_logout(self):
        self.click(HomeLocators.button_logout)

    @allure.step("Ambil elemen tombol Signup / Login setelah logout")
    def button_signup_login(self):
        return self.page.locator(HomeLocators.button_signup_login)
