from tests.Test_Base import TestBase

class TestLogin(TestBase):
    def test_registration(self,page):
        self.setup_steps(page)
        self.login_steps.open_url("https://www.saucedemo.com/")

        self.login_steps.enter_username("standard_user")
        self.login_steps.enter_password("secret_sauce")
        self.login_steps.click_login()