import allure
import time
from selenium.webdriver.support import expected_conditions as EC
from pages.order_feed_page import OrderFeedPage
from pages.main_page import MainPage
from urls import Url
from locators import OrderFeedLocators

@allure.feature("Лента заказов")
class TestMainPage:
    @allure.title("При создании нового заказа счетчик'Выполнено за все время' увеличивается")
    def test_total_orders_counter_increases(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        order_feed = OrderFeedPage(authorized_driver)
        
        authorized_driver.get(Url.ORDER_FEED_URL)
        initial_total = int(order_feed.get_total_orders_count())
        
        authorized_driver.get(Url.MAIN_URL)
        main_page.create_order()

        authorized_driver.get(Url.ORDER_FEED_URL)
        
        time.sleep(2) 
        authorized_driver.refresh() 
    
        new_total = int(order_feed.get_total_orders_count())
    
        assert new_total == initial_total + 1

    @allure.title("При создании нового заказа счетчик'Выполнено за сегодня' увеличивается")
    def test_today_orders_counter_increases(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        order_feed = OrderFeedPage(authorized_driver)
                
        authorized_driver.get(Url.ORDER_FEED_URL)
        initial_today = int(order_feed.get_today_orders_count())
    
        authorized_driver.get(Url.MAIN_URL)
        main_page.create_order()
                
        authorized_driver.get(Url.ORDER_FEED_URL)
                
        time.sleep(2) 
        authorized_driver.refresh()
                
        new_today = int(order_feed.get_today_orders_count())
        
        assert new_today == initial_today + 1

    @allure.title("После оформления заказа его номер появляется в разделе «В работе».")
    def test_number_orders_in_progress(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        order_feed = OrderFeedPage(authorized_driver)

        authorized_driver.get(Url.MAIN_URL)
        order_number = main_page.create_order()      

        authorized_driver.get(Url.ORDER_FEED_URL)
        authorized_driver.get(Url.ORDER_FEED_URL)
        time.sleep(0.5) 

        assert order_feed.is_order_in_progress(order_number)



