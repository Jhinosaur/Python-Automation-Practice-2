from pages.LoginPage import LoginPage

class LoginSteps:
    def __init__(self,page):
        self.page = page
        self.login_page = LoginPage(page)

    def open_url(self, url):
        self.page.goto(url)

    def enter_username(self,name):
        self.page.locator(self.login_page.login_username).fill(name)
    
    def enter_password(self,password):
        self.page.locator(self.login_page.login_password).fill(password)

    def click_login(self):
        self.page.locator(self.login_page.login_button).click()