import pytest
import logging
from pages.search_page import SearchPage

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@pytest.mark.search
class TestSearch:
    def test_valid_search(self, driver):
        """Проверяет, что поиск возвращает результаты для валидного запроса."""
        search_page = SearchPage(driver)
        search_page.open()
        search_page.search("iPhone")
        results_count = search_page.get_search_results_count()
        assert results_count > 0

    def test_no_results_search(self, driver):
        """Проверяет поведение при отсутствии результатов поиска."""
        search_page = SearchPage(driver)
        search_page.open()
        search_page.search("nonexistentproduct123")
        message = search_page.get_no_results_message()
        assert "Нет товаров, которые соответствуют критериям поиска" in message