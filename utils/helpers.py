from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def send_keys_with_check(driver, element_locator, value):
    element = WebDriverWait(driver, 10).until(EC.presence_of_element_located(element_locator))
    element.clear()
    element.send_keys(value)
    WebDriverWait(driver, 5).until(lambda d: d.find_element(*element_locator).get_attribute('value') == value)