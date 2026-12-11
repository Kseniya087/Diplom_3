import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, OrderFeedLocators


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))
    
    def click(self, locator):
        try:
            self.wait.until(
                EC.invisibility_of_element_located(MainPageLocators.OVERLAY)
                )
        except:
            pass
    
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    
    @allure.step("Проверить, что текущий URL содержит: {text}")
    def is_url_contains(self, text):
        return text in self.driver.current_url


    @allure.step("Кликнуть через JavaScript")
    def click_js(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

  
    @allure.step("Удалить оверлей")
    def remove_overlay(self):
        self.driver.execute_script("""
            var overlay = document.querySelector('.Modal_modal__overlay__x2ZCr');
            if (overlay) { overlay.remove(); }
        """)
        
    
    @allure.step("Получить весь текст страницы")
    def get_page_text(self):
        return self.driver.find_element(*OrderFeedLocators.ORDERS_LIST).text

    @allure.step("Перетащить элемент через JavaScript")
    def drag_and_drop_js(self, source, target):
        self.driver.execute_script("""
            var source = arguments[0];
            var target = arguments[1];
        
            var dragStartEvent = new DragEvent('dragstart', {bubbles: true, cancelable: true});
            var dragEnterEvent = new DragEvent('dragenter', {bubbles: true, cancelable: true});
            var dragOverEvent = new DragEvent('dragover', {bubbles: true, cancelable: true});
            var dropEvent = new DragEvent('drop', {bubbles: true, cancelable: true});
            var dragEndEvent = new DragEvent('dragend', {bubbles: true, cancelable: true});

            source.dispatchEvent(dragStartEvent);
            target.dispatchEvent(dragEnterEvent);
            target.dispatchEvent(dragOverEvent);
            target.dispatchEvent(dropEvent);
            source.dispatchEvent(dragEndEvent);
        """, source, target)

    