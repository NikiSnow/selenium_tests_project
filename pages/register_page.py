import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import send_keys_with_check

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class RegisterPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://demo-opencart.ru/index.php?route=account/register"
        self.firstname_input = (By.ID, "input-firstname")
        self.lastname_input = (By.ID, "input-lastname")
        self.email_input = (By.ID, "input-email")
        self.telephone_input = (By.ID, "input-telephone")
        self.password_input = (By.ID, "input-password")
        self.password_confirm_input = (By.ID, "input-confirm")
        self.agree_checkbox = (By.NAME, "agree")
        self.continue_button = (By.XPATH, "//input[@value='Продолжить']")
        self.error_message = (By.CLASS_NAME, "alert-danger")

    def open(self):
        logger.info("Открытие страницы регистрации")
        self.driver.get(self.url)

    def register(self, firstname, lastname, email, telephone, password):
        logger.info(f"Регистрация с email: {email}")
        send_keys_with_check(self.driver, self.firstname_input, firstname)
        send_keys_with_check(self.driver, self.lastname_input, lastname)
        send_keys_with_check(self.driver, self.email_input, email)
        send_keys_with_check(self.driver, self.telephone_input, telephone)
        send_keys_with_check(self.driver, self.password_input, password)
        send_keys_with_check(self.driver, self.password_confirm_input, password)
        agree_elem = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.agree_checkbox))
        if not agree_elem.is_selected():
            agree_elem.click()
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.continue_button)).click()

    def get_error_message(self):
        logger.info("Получение сообщения об ошибке регистрации")
        return WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located(self.error_message)
        ).text