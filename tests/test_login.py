'''from Demo_Tricentis_Frameworks.pages.login_page import LoginPage
import pytest

@pytest.mark.smoke
def test_valid_login(setup_and_teardown): ## setup tear return driver object
    lp = LoginPage(setup_and_teardown)
    lp.click_login()
    lp.enter_email("tweety123@gmail.com")
    lp.enter_password("12345@123")
    lp.click_login_button()

@pytest.mark.regression
def test_invalid_login(setup_and_teardown):
    lp = LoginPage(setup_and_teardown)
    lp.click_login()
    lp.enter_email("twe@gmail.com")
    lp.enter_password("123")
    lp.click_login_button()'''

from Demo_Tricentis_Frameworks.pages.login_page import LoginPage
import pytest
from Demo_Tricentis_Frameworks.utilities import read_excel

@pytest.mark.smoke
@pytest.mark.parametrize("username,password", read_excel.get_data())
def test_valid_login(setup_and_teardown,username,password): 
    lp = LoginPage(setup_and_teardown)
    lp.click_login()
    lp.enter_email(username)
    lp.enter_password(password)
    lp.click_login_button()