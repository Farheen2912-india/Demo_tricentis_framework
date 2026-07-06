from Demo_Tricentis_Frameworks.pages.register_page import RegisterPage
import pytest

def test_register_page(setup_and_teardown):
    rp = RegisterPage(setup_and_teardown)
    rp.click_register()
    rp.click_gender()
    rp.enter_first_name("Farheenn")
    rp.enter_last_name("khannn")
    rp.enter_email("farheenn@gmail.com")
    rp.enter_password("Farheen@123")
    rp.enter_confirm_password("Farheen@123")
    rp.click_register_button()