import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from urls import Urls
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture(scope='function')
def driver():
    options = Options()
    driver = webdriver.Firefox(options=options)
    urls = Urls()
    driver.get(urls.MAIN_PAGE)
    driver.maximize_window()
    
    # Автоматически принимаем куки
    try:
        cookie_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "rcc-confirm-button"))
        )
        cookie_button.click()
    except:
        pass  # Если кнопки куки нет, продолжаем
    
    yield driver
    driver.quit()
