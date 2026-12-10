from selenium.webdriver.common.by import By


class MainPageLocators:
    OVERLAY = (By.CSS_SELECTOR, ".Modal_modal__overlay__x2ZCr")
    CONSTRUCTOR_BTN = (By.XPATH,"//a[.//p[text()='Конструктор']]")
    ORDER_FEED_BTN = (By.XPATH, "//a[.//p[text()='Лента Заказов']]")

    FIRST_INGREDIENT = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient')]") 
    DROP_ZONE_TOP = (By.XPATH, "//span[text()='Перетяните булочку сюда (верх)']")
    FIRST_INGREDIENT_COUNTER = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]//p[contains(@class, 'counter_counter__num')]")
    BUTTON_ORDER = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")


class ModalLocators:
    MODAL_TITLE = (By.XPATH, "//h2[text()= 'Детали ингредиента']")
    CLOSE_BTN = (By.XPATH, "//button[contains(@class, 'Modal_modal__close_modified')]")
    

class OrderFeedLocators:
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    ORDERS_LIST = (By.TAG_NAME, "body")
   

class OrderModalLocators:
    MODAL_WINDOW = (By.XPATH, "//div[contains(@class, 'Modal_modal__contentBox')]")
    ORDER_NUMBER_TEXT = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]")
    CLOSE_MODAL_BTN = (By.XPATH, "//div[contains(@class, 'Modal_modal')]//button[contains(@class, 'close')]")

class UserLocators:
    BUTTON_PERSONAL_ACCOUNT = ( By.XPATH,"//a[.//p[contains(text(), 'Личный Кабинет')]]")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input.input__textfield") 
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input.input__textfield[type='password']")  
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']") 
    


