from pages.base_page import BasePage
from locators import OrderFeedLocators
import allure
from selenium.webdriver.support import expected_conditions as EC


class OrderFeedPage(BasePage):
    @allure.step("Получить счетчик 'Выполнено за все время'")
    def get_total_orders_count(self):
        return self.find_element(OrderFeedLocators.TOTAL_ORDERS_COUNTER).text
        
    @allure.step("Получить счетчик 'Выполнено за сегодня'")
    def get_today_orders_count(self):
        return self.find_element(OrderFeedLocators.TODAY_ORDERS_COUNTER).text

    @allure.step("Проверить наличие заказа в разделе 'В работе'")
    def is_order_in_progress(self, order_number):
        return str(order_number) in self.get_page_text()

    @allure.step("Дождаться появления заказа в разделе 'В работе'")
    def wait_for_order_in_progress(self, order_number):
        self.wait.until(EC.text_to_be_present_in_element(OrderFeedLocators.ORDERS_LIST, str(order_number)))
