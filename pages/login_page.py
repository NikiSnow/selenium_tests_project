import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import send_keys_with_check

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://demo-opencart.ru/index.php?route=account/login"
        self.email_input = (By.ID, "input-email")
        self.password_input = (By.ID, "input-password")
        self.login_button = (By.XPATH, "//input[@value='Войти']")
        self.error_message = (By.CLASS_NAME, "alert-danger")

    def open(self):
        logger.info("Открытие страницы входа")
        self.driver.get(self.url)

    def login(self, email, password):
        logger.info(f"Вход с email: {email}")
        send_keys_with_check(self.driver, self.email_input, email)
        send_keys_with_check(self.driver, self.password_input, password)
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.login_button)).click()

    def get_error_message(self):
        logger.info("Получение сообщения об ошибке")
        return WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located(self.error_message)
        ).text