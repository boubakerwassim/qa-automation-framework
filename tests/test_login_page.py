from pages.login_page import LoginPage
from utils.driver_factory import get_driver


def test_login_page_success():
    driver = get_driver()
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login("tomsmith", "SuperSecretPassword!")

    assert "You logged into a secure area!" in login_page.get_success_message()

    driver.quit()
