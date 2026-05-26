from steps.LoginSteps import LoginSteps


class TestBase:

    def setup_method(self, method):

        self.login_steps = None

    def setup_steps(self, page):
        self.login_steps = LoginSteps(page)
        