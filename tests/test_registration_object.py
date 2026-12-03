import uuid
import logging
import allure

from models.user import User
from pages.registration_page import RegistrationPage

logger = logging.getLogger(__name__)

@allure.title("Successful registration")
@allure.feature("REGISTRATION")
@allure.story("Successful registration")
@allure.description("User successfully registers with a unique email and valid password")
def test_registration_success(driver):
    registration_page = RegistrationPage(driver)

    random_suffix = uuid.uuid4().hex[:8]
    user = User(
        f"kristina_test{random_suffix}@gmail.com",
        "Aa1234567!"
    )
    logger.info("Testing successful registration")
    registration_page.open_registration_page()
    registration_page.fill_email_field(user.username)
    registration_page.fill_password_field(user.password)
    registration_page.click_on_registration_button()

    assert registration_page.is_sign_out_displayed() is True

@allure.title("Registration with invalid email")
@allure.feature("REGISTRATION")
@allure.story("Negative registration")
def test_registration_with_wrong_email(driver):
    registration_page = RegistrationPage(driver)

    user = User(
        "kristitomashgmail.com",
        "Aa1234567!"
    )
    registration_page.open_registration_page()
    registration_page.fill_email_field(user.username)
    registration_page.fill_password_field(user.password)
    registration_page.click_on_registration_button()

    assert "Wrong email or password format" in registration_page.get_alert_text()
    registration_page.accept_alert()

@allure.title("Registration with invalid password")
@allure.feature("REGISTRATION")
@allure.story("Negative registration")
def test_registration_with_wrong_password(driver):
    registration_page = RegistrationPage(driver)

    user = User(
        "kristitomash@gmail.com",
        "Aa1234567"
    )
    registration_page.open_registration_page()
    registration_page.fill_email_field(user.username)
    registration_page.fill_password_field(user.password)
    registration_page.click_on_registration_button()

    assert "Wrong email or password format" in registration_page.get_alert_text()
    registration_page.accept_alert()

@allure.title("Registration with existing user")
@allure.feature("REGISTRATION")
@allure.story("Negative registration")
def test_registration_with_already_existed(driver):
    registration_page = RegistrationPage(driver)

    user = User(
        "kristitomash@gmail.com",
        "Aa1234567!"
    )
    registration_page.open_registration_page()
    registration_page.fill_email_field(user.username)
    registration_page.fill_password_field(user.password)
    registration_page.click_on_registration_button()

    assert registration_page.get_alert_text() == "User already exist"
    registration_page.accept_alert()