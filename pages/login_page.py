import allure
from pages.base_page import BasePage
from locators import UserLocators
from credentials import AUTH_EMAIL, AUTH_PASSWORD

class LoginPage(BasePage):
    @allure.step("Авторизация пользователя")
    def login(self):
        self.click(UserLocators.BUTTON_PERSONAL_ACCOUNT)
        self.find_element(UserLocators.EMAIL_INPUT).send_keys(AUTH_EMAIL)  
        self.find_element(UserLocators.PASSWORD_INPUT).send_keys(AUTH_PASSWORD)
        self.click(UserLocators.LOGIN_BUTTON)