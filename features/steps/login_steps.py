from behave import given, when, then

from pages.login_page import LoginPage


@given('I open the login page')
def step_open_login_page(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.open()


@when('I enter the username "{username}"')
def step_enter_username(context, username):
    context.login_page.enter_username(username)


@when('I enter the password "{password}"')
def step_enter_password(context, password):
    context.login_page.enter_password(password)


@when('I click the login button')
def step_click_login_button(context):
    context.login_page.click_login()


@when('I log in with username "{username}" and password "{password}"')
def step_login(context, username, password):
    context.login_page.login(username, password)


@then('I should see the success message "{message}"')
def step_verify_success_message(context, message):
    assert message in context.login_page.get_success_message()
