from time import sleep
from selenium.webdriver.common.by import By
from Demo_Tricentis_Frameworks.pages.base_page import BasePage

class RegisterPage(BasePage):
    register_link = (By.LINK_TEXT, "Register")
    gender = (By.ID,"gender-female")
    first_name = (By.ID,"FirstName")
    last_name = (By.ID,"LastName")
    email = (By.ID,"Email")
    password = (By.ID,"Password")
    confirm_password = (By.ID,"ConfirmPassword")
    register_button = (By.ID,"register-button")

    def click_register(self):
        self.click(self.register_link)

    def click_gender(self):
        self.click(self.gender)

    def enter_first_name(self,firstname):
        self.enter_text(self.first_name, firstname)

    def enter_last_name(self,lastname):
        self.enter_text(self.last_name, lastname)

    def enter_email(self,email):
        self.enter_text(self.email, email)

    def enter_password(self,password):
        self.enter_text(self.password, password)

    def enter_confirm_password(self,password):
        self.enter_text(self.confirm_password, password)

    def click_register_button(self):
        self.click(self.register_button)