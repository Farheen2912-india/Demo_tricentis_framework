import pytest

from selenium import webdriver

@pytest.fixture
def setup_and_teardown():  ## fixture
    driver = webdriver.Chrome()   ## setup part
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com")
    yield driver ## operation performed
    driver.quit()  ## teardown

# cross browser testing

'''import pytest
from selenium import webdriver

@pytest.fixture(params=['chrome', 'edge', 'firefox'])
def setup_and_teardown(request):
    parameter = request.param ## store the current parameter

    if parameter == 'chrome':
        driver = webdriver.Chrome()

    elif parameter == 'edge':
        driver = webdriver.Edge()

    elif parameter == 'firefox':
        driver = webdriver.Firefox()

    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com")
    yield driver
    driver.quit()
'''