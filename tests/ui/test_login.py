import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


@pytest.mark.ui
@allure.feature("Авторизация")
@allure.story("Вход по логину и паролю")
@allure.title("UI-01: успешная авторизация в YouGile")
def test_successful_login(authorized_driver: WebDriver) -> None:
    with allure.step("Проверить успешную авторизацию"):
        profile = authorized_driver.find_element(
            By.CSS_SELECTOR,
            '[data-testid="profile-menu-item"]',
        )

        assert profile.is_displayed(), (
            "Профиль пользователя не отображается"
        )

        assert "Мой профиль" in profile.text, (
            "Не найден ожидаемый профиль пользователя"
        )
