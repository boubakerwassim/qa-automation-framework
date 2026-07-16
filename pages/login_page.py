from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        # Locators
        self.username = (By.ID, "username")
        self.password = (By.ID, "password")
        self.login_button = (By.CSS_SELECTOR, "button[type='submit']")
        self.success_message = (By.CSS_SELECTOR, ".flash.success")

    def _wait_for_visible_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def _wait_for_clickable_element(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def open(self):
        self.driver.get("https://the-internet.herokuapp.com/login")

    def enter_username(self, username):
        element = self._wait_for_visible_element(self.username)
        element.clear()
        element.send_keys(username)

    def enter_password(self, password):
        element = self._wait_for_visible_element(self.password)
        element.clear()
        element.send_keys(password)

    def click_login(self):
        self._wait_for_clickable_element(self.login_button).click()

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_success_message(self):
        return self._wait_for_visible_element(self.success_message).text
