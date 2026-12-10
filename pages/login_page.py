import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage

class LoginPage(BasePage):

    URL = "https://www.saucedemo.com/"

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    @allure.step("Відкриття сторінки авторизації")
    def open(self):
        self.open_url(self.URL)

    @allure.step("Введення імені користувача: {username}")
    def enter_username(self, username):
        self.enter_text(self.USERNAME, username)

    @allure.step("Введення пароля")
    def enter_password(self, password):
        self.enter_text(self.PASSWORD, password)

    @allure.step("Натискання кнопки входу")
    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    @allure.step("Авторизація користувача: {username}")
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    @allure.step("Отримання повідомлення про помилку")
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)