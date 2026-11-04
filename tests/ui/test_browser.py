
import allure
import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.ui
@allure.feature("Браузер")
@allure.story("Запуск Chrome")
@allure.title("Проверка запуска Chrome через Selenium")
def test_chrome_starts() -> None:
    with allure.step("Запустить Chrome"):
        driver = webdriver.Chrome()

    try:
        with allure.step("Открыть страницу YouGile"):
            driver.get("https://yougile.com")

        with allure.step("Проверить загрузку страницы"):
            WebDriverWait(driver, 15).until(
                lambda browser: browser.execute_script(
                    "return document.readyState"
                ) == "complete"
            )

            assert driver.current_url.rstrip("/") in (
                "https://yougile.com",
                "https://ru.yougile.com",
            )
    finally:
        driver.quit()
