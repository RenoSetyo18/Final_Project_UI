import allure
from pages.search_pages import SearchPage
from data.data import SEARCH_DATA


@allure.epic("Final Project UI - Automation Exercise")
@allure.feature("Search")
class TestSearch:

    @allure.story("Positive Test")
    @allure.title("UI_005: Login terlebih dahulu lalu pencarian produk spesifik 'Blue Top'")
    def test_search_valid_product(self, login):
        # Menggunakan fixture `login` sesuai arahan mentor: login dulu sebelum masuk Products & Search
        search_page = SearchPage(login)
        search_page.go_to_products()
        search_page.search_product(SEARCH_DATA["valid_keyword"])
        search_page.verify_searched_header()

        assert search_page.get_results_count() > 0
        product_names = search_page.get_product_names()
        assert any(
            SEARCH_DATA["valid_keyword"].lower() in name.lower() for name in product_names
        ), f"Expected '{SEARCH_DATA['valid_keyword']}' in {product_names}"

    @allure.story("Negative Test")
    @allure.title("UI_006: Pencarian produk dengan kata kunci yang tidak ditemukan")
    def test_search_nonexistent_product(self, login):
        search_page = SearchPage(login)
        search_page.go_to_products()
        search_page.search_product(SEARCH_DATA["invalid_keyword"])
        search_page.verify_searched_header()
        assert search_page.get_results_count() == 0

    @allure.story("Negative Test")
    @allure.title("UI_007: Pencarian produk dengan input kosong")
    def test_search_empty_keyword(self, login):
        search_page = SearchPage(login)
        search_page.go_to_products()
        search_page.search_product(SEARCH_DATA["empty_keyword"])
        search_page.verify_all_products_header()
        assert search_page.get_results_count() > 0
