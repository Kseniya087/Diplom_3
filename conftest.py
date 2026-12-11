import pytest
from selenium import webdriver
from urls import Url
from pages.login_page import LoginPage
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators
from selenium.webdriver.support.ui import WebDriverWait

@pytest.fixture(params=["chrome", "firefox"])
def browser(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
    elif request.param == "firefox":
        driver = webdriver.Firefox()
    
    driver.maximize_window()
    driver.implicitly_wait(20)
    
    yield driver
    driver.quit()


@pytest.fixture
def authorized_driver(browser):
    browser.get(Url.MAIN_URL)
    login_page = LoginPage(browser)
    login_page.login()
    WebDriverWait(browser, 10).until(EC.visibility_of_element_located(MainPageLocators.BUTTON_ORDER))
    yield browser