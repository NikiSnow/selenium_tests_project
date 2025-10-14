import pytest
from selenium import webdriver

@pytest.fixture(scope="module")
def driver():
    #driver = webdriver.Chrome(executable_path="drivers/chromedriver.exe")  # Или просто webdriver.Chrome() если в PATH
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()