import pytest
import time
import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.register_page import RegisterPage

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@pytest.mark.register
class TestRegister:
    def test_successful_registration(self, driver):
        """Проверяет успешную регистрацию новой учетной записи."""
        register_page = RegisterPage(driver)
        register_page.open()
        unique_email = f"test{int(time.time())}@example.com"
        WebDriverWait(driver, 10).until(EC.url_contains("account/register"))
        register_page.register("John", "Doe", unique_email, "1234567890", "password123")
        WebDriverWait(driver, 10).until(EC.url_contains("account/success"))
        assert "account/success" in driver.current_url
        # Выход из аккаунта после успешной регистрации для сброса сессии
        logger.info("Выход из аккаунта после регистрации")
        driver.get("https://demo-opencart.ru/index.php?route=account/logout")
        WebDriverWait(driver, 10).until(EC.url_contains("account/logout"))
        assert "account/logout" in driver.current_url
        driver.delete_all_cookies()

    def test_duplicate_registration(self, driver):
        """Проверяет ошибку при повторной регистрации с существующим email."""
        register_page = RegisterPage(driver)
        register_page.open()
        WebDriverWait(driver, 10).until(EC.url_contains("account/register"))
        # Используйте email, который уже зарегистрирован
        register_page.register("John", "Doe", "Opop2@Test.com", "1234567890", "password123")
        error_message = register_page.get_error_message()
        assert "Данный E-Mail уже зарегистрирован!" in error_message