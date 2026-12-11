import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.login_page import LoginPage


@pytest.mark.ui
@allure.feature("Авторизация")
@allure.story("Вход по логину и паролю")
@allure.title("UI-01: успешная авторизация в YouGile")
def test_successful_login(authorized_driver: WebDriver) -> None:
    login_page = LoginPage(authorized_driver)

    with allure.step("Проверить успешную авторизацию"):
        profile_text = login_page.get_profile_text()

        assert "Мой профиль" in profile_text, (
            "Не найден ожидаемый профиль пользователя"
        )
