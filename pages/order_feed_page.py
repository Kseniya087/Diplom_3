from pages.base_page import BasePage
from locators import OrderFeedLocators
import allure

class OrderFeedPage(BasePage):
    @allure.step("Получить счетчик 'Выполнено за все время'")
    def get_total_orders_count(self):
        return self.find_element(OrderFeedLocators.TOTAL_ORDERS_COUNTER).text
        
    @allure.step("Получить счетчик 'Выполнено за сегодня'")
    def get_today_orders_count(self):
        return self.find_element(OrderFeedLocators.TODAY_ORDERS_COUNTER).text

    @allure.step("Проверить наличие заказа в разделе 'В работе'")
    def is_order_in_progress(self, order_number):
        page_text = self.driver.find_element(*OrderFeedLocators.ORDERS_LIST).text
    
        return str(order_number) in page_text
