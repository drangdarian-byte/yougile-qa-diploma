import os

import allure
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage


load_dotenv()


@pytest.mark.ui
@allure.feature("Авторизация")
@allure.story("Вход по логину и паролю")
@allure.title("UI-01: успешная авторизация в YouGile")
def test_successful_login() -> None:
    email = os.getenv("YOUGILE_UI_LOGIN")
    password = os.getenv("YOUGILE_UI_PASSWORD")

    assert email, "YOUGILE_UI_LOGIN не указан в .env"
    assert password, "YOUGILE_UI_PASSWORD не указан в .env"

    driver = webdriver.Chrome()

    try:
        page = LoginPage(driver)

        with allure.step("Открыть страницу авторизации"):
            page.open()

        with allure.step("Ввести логин и пароль"):
            page.login(email, password)

        with allure.step("Проверить успешную авторизацию"):
            profile = WebDriverWait(driver, 20).until(
                EC.visibility_of_element_located(
                    (
                        By.CSS_SELECTOR,
                        '[data-testid="profile-menu-item"]',
                    )
                )
            )

            assert "Мой профиль" in profile.text, (
                "После авторизации не найден профиль пользователя"
            )

    finally:
        driver.quit()
