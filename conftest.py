import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="function")
def browser():
    options = Options()
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    driver.set_window_size(1920, 1080) 
    
    yield driver
    driver.quit()