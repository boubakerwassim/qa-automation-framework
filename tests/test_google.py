from pages.google_page import GooglePage
from utils.driver_factory import get_driver


def test_google_title():
    driver = get_driver()

    google = GooglePage(driver)
    google.open()

    assert "Google" in google.get_title()

    driver.quit()