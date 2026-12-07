import allure
from pages.base_page import BasePage
from locators.locators import HomeLocators, SearchLocators


class SearchPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    @allure.step("Klik menu Products")
    def go_to_products(self):
        self.click(HomeLocators.button_products)
        self.should_be_visible(SearchLocators.all_products_header)

    @allure.step("Cari produk dengan kata kunci: '{keyword}'")
    def search_product(self, keyword: str):
        self.fill(SearchLocators.input_search, keyword)
        self.click(SearchLocators.button_search)

    @allure.step("Verifikasi header Searched Products muncul")
    def verify_searched_header(self):
        self.should_be_visible(SearchLocators.searched_products_header)

    @allure.step("Verifikasi header All Products muncul")
    def verify_all_products_header(self):
        self.should_be_visible(SearchLocators.all_products_header)

    @allure.step("Hitung jumlah produk hasil pencarian")
    def get_results_count(self) -> int:
        return self.page.locator(SearchLocators.product_items).count()

    @allure.step("Ambil semua teks nama produk hasil pencarian")
    def get_product_names(self) -> list[str]:
        return self.page.locator(SearchLocators.product_names).all_inner_texts()
