from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators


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