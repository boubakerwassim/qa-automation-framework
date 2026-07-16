from playwright_framework.pages.login_page import LoginPage


def test_successful_login(page):

    login = LoginPage(page)

    login.open()

    login.login(
        "tomsmith",
        "SuperSecretPassword!"
    )

    assert "You logged into a secure area!" in login.success_message()