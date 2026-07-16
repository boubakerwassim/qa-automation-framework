from playwright_framework.pages.base_page import BasePage


class LoginPage(BasePage):

    URL = "https://the-internet.herokuapp.com/login"

    def __init__(self, page):
        super().__init__(page)

    def open(self):
        super().open(self.URL)

    def login(self, username, password):
        self.fill("#username", username)
        self.fill("#password", password)
        self.click("button[type='submit']")

    def success_message(self):
        return self.text("#flash")