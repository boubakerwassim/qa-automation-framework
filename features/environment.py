from utils.driver_factory import get_driver


def before_scenario(context, scenario):
    context.driver = get_driver()
    context.login_page = None


def after_scenario(context, scenario):
    if getattr(context, "driver", None) is not None:
        context.driver.quit()
