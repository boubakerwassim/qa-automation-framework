from pages.login_page import LoginPage
from utils.driver_factory import get_driver


def test_login():
    driver = get_driver()

    login = LoginPage(driver)
    login.open()
    login.login("tomsmith", "SuperSecretPassword!")

    assert "You logged into a secure area!" in login.get_success_message()

    driver.quit()