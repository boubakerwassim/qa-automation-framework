class LoginPage:

    URL = "https://the-internet.herokuapp.com/login"

    def __init__(self, page):
        self.page = page

    def open(self):
        self.page.goto(self.URL)

    def login(self, username, password):
        self.page.locator("#username").fill(username)
        self.page.locator("#password").fill(password)
        self.page.locator("button[type='submit']").click()

    def success_message(self):
        return self.page.locator("#flash").text_content()