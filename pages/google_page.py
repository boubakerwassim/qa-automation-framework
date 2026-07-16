from selenium.webdriver.common.by import By


class GooglePage:

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get("https://www.google.com")

    def get_title(self):
        return self.driver.title