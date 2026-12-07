import allure
from playwright.sync_api import expect


class BasePage:
    def __init__(self, page):
        self.page = page

    @allure.step("Buka URL: {url}")
    def open_url(self, url: str):
        for attempt in range(3):
            self.page.goto(url, wait_until="domcontentloaded")
            heavy_load = self.page.get_by_text(
                "This website is under heavy load",
                exact=False,
            )
            if heavy_load.count() == 0:
                return
            if attempt < 2:
                self.page.wait_for_timeout(3000)

    @allure.step("Klik elemen: {selector}")
    def click(self, selector: str):
        self.page.locator(selector).first.click()

    @allure.step("Isi input {selector} dengan '{value}'")
    def fill(self, selector: str, value: str):
        self.page.locator(selector).first.fill(value)

    @allure.step("Verifikasi elemen terlihat: {selector}")
    def should_be_visible(self, selector: str):
        expect(self.page.locator(selector).first).to_be_visible()
