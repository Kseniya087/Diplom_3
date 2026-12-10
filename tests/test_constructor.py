import allure
from pages.main_page import MainPage
from urls import Url


@allure.feature("Главная страница")
class TestMainPage:
    @allure.title("Переход по клику на раздел 'Лента заказов'")
    def test_click_order_feed(self, browser):
        main_page = MainPage(browser)
        browser.get(Url.MAIN_URL)
        
        main_page.click_order_feed()
        
        assert "/feed" in browser.current_url

    @allure.title("Переход по клику на раздел 'Конструктор'")
    def test_click_constructor_from_order_feed(self, browser):
        main_page = MainPage(browser)
        browser.get(Url.MAIN_URL)

        main_page.click_order_feed()
        assert "/feed" in browser.current_url

        main_page.click_constructor()
        assert "/feed" not in browser.current_url

    @allure.title("При клике на 'Ингредиент' появляется окно с деталями")
    def test_click_ingredient_modal_opened(self, browser):
        main_page = MainPage(browser)
        browser.get(Url.MAIN_URL)

        main_page.click_ingredient()
        assert main_page.is_modal_opened()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_close_modal_by_click_cross(self, browser):
        main_page = MainPage(browser)
        browser.get(Url.MAIN_URL)

        main_page.click_ingredient()
        assert main_page.is_modal_opened()

        main_page.close_modal()
        assert main_page.is_modal_closed()

    
    @allure.title("При добавлении ингредиента в заказ счетчик увеличивается")
    def test_add_ingredient_counter_increases(self, browser):
        main_page = MainPage(browser)
        browser.get(Url.MAIN_URL)
    
        initial_count = int(main_page.get_first_bun_counter())
    
        main_page.drag_and_drop_bun()
    
        new_count = int(main_page.get_first_bun_counter())
    
        assert new_count == initial_count + 2
