import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import send_keys_with_check

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SearchPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://demo-opencart.ru/"
        self.search_input = (By.NAME, "search")
        self.search_button = (By.CLASS_NAME, "btn-default")
        self.search_results = (By.CLASS_NAME, "product-layout")
        self.no_results_message = (By.ID, "content")

    def open(self):
        logger.info("Открытие страницы поиска")
        self.driver.get(self.url)

    def search(self, query):
        logger.info(f"Поиск по запросу: {query}")
        send_keys_with_check(self.driver, self.search_input, query)
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.search_button)).click()

    def get_search_results_count(self):
        return len(self.driver.find_elements(*self.search_results))

    def get_no_results_message(self):
        logger.info("Получение сообщения об отсутствии результатов")
        return WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located(self.no_results_message)
        ).text