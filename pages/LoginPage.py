class LoginPage:
    def __init__(self,page):
        self.page = page
    
    login_username = "[data-test=username]"
    login_password = "[data-test=password]"
    login_button = "[data-test=login-button]"