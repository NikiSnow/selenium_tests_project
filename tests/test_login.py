import pytest
import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@pytest.mark.login
class TestLogin:
    def test_successful_login(self, driver):
        """Проверяет успешный вход с корректными учетными данными."""
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("Opop2@Test.com", "asd123OPOP")
        WebDriverWait(driver, 10).until(EC.url_contains("account/account"))
        assert "account/account" in driver.current_url
        # Выход из аккаунта
        logger.info("Выход из аккаунта")
        driver.get("https://demo-opencart.ru/index.php?route=account/logout")
        WebDriverWait(driver, 10).until(EC.url_contains("account/logout"))
        assert "account/logout" in driver.current_url
        driver.delete_all_cookies()

    def test_failed_login(self, driver):
        """Проверяет вход с некорректными учетными данными."""
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("wrong@example.com", "wrongpassword")
        error_message = login_page.get_error_message()
        assert "Неправильно заполнены поле E-Mail и/или пароль!" in error_message