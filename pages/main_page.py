from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, ModalLocators, OrderModalLocators
import allure
from selenium.webdriver.common.action_chains import ActionChains

class MainPage(BasePage):
    @allure.step("Кликнуть на 'Конструктор'")
    def click_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BTN)

    @allure.step("Проверить, что открыта страница 'Конструктора'")
    def is_constructor_page_opened(self):
        return self.is_url_contains("feed") == False

    @allure.step("Кликнуть на 'Лента заказов'")
    def click_order_feed(self):
        self.click(MainPageLocators.ORDER_FEED_BTN)

    @allure.step("Кликнуть на ингредиент")
    def click_ingredient(self):
        self.click(MainPageLocators.FIRST_INGREDIENT)

    @allure.step("Проверить,что модальное окно открылось")
    def is_modal_opened(self):
        element = self.find_element(ModalLocators.MODAL_TITLE)
        return element.is_displayed()
        
    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        self.remove_overlay()
        button = self.find_element(ModalLocators.CLOSE_BTN)
        ActionChains(self.driver).move_to_element(button).click().perform()
        self.wait.until(EC.invisibility_of_element_located(ModalLocators.CLOSE_BTN))

    @allure.step("проверить, что модальное окно закрылось")
    def is_modal_closed(self):
        try:
            self.wait.until(
                EC.invisibility_of_element_located(ModalLocators.MODAL_TITLE))
            return True
        except:
                return False

    @allure.step("Получение значение счетчика первой булки")
    def get_first_bun_counter(self):
        element = self.find_element(MainPageLocators.FIRST_INGREDIENT_COUNTER)
        return element.text if element.text else "0"

    @allure.step("Перетащить булочку в конструктор")
    def drag_and_drop_bun(self):
        source = self.find_element(MainPageLocators.FIRST_INGREDIENT)
        target = self.find_element(MainPageLocators.DROP_ZONE_TOP)
    
        browser_name = self.driver.capabilities['browserName'].lower()
    
        if browser_name == 'firefox':
            self.drag_and_drop_js(source, target)
        else:
            ActionChains(self.driver).drag_and_drop(source, target).perform()
        self.wait.until(EC.text_to_be_present_in_element(MainPageLocators.FIRST_INGREDIENT_COUNTER, "2"))

    @allure.step("Создать заказ и получить номер")
    def create_order(self):
        self.drag_and_drop_bun()
    
        self.click_js(MainPageLocators.BUTTON_ORDER)

    
        self.wait.until(EC.visibility_of_element_located(OrderModalLocators.MODAL_WINDOW))
        self.wait.until_not(EC.text_to_be_present_in_element(OrderModalLocators.ORDER_NUMBER_TEXT, "9999"))
    
        order_number = self.find_element(OrderModalLocators.ORDER_NUMBER_TEXT).text

        self.close_modal()

        return order_number