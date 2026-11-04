import os
import time
from collections.abc import Iterator
from collections.abc import Callable

import allure
import pytest
import requests
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage


load_dotenv()


# ==========================================
# PYTEST OPTIONS
# ==========================================


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--demo",
        action="store_true",
        default=False,
        help="Замедлить UI-тесты для демонстрации",
    )


@pytest.fixture
def demo_pause(
    request: pytest.FixtureRequest,
) -> Callable[[float], None]:
    demo_mode = request.config.getoption("--demo")

    def pause(seconds: float = 2.0) -> None:
        if demo_mode:
            time.sleep(seconds)

    return pause


# ==========================================
# API FIXTURES
# ==========================================


@pytest.fixture(scope="session")
def api_url() -> str:
    return os.environ.get(
        "YOUGILE_BASE_URL",
        "https://yougile.com/api-v2",
    ).rstrip("/")


@pytest.fixture(scope="session")
def project_id() -> str:
    value = os.getenv("YOUGILE_PROJECT_ID")
    if not value:
        pytest.fail("YOUGILE_PROJECT_ID не указан в .env")
    return value


@pytest.fixture(scope="session")
def board_id() -> str:
    value = os.getenv("YOUGILE_BOARD_ID")
    if not value:
        pytest.fail("YOUGILE_BOARD_ID не указан в .env")
    return value


@pytest.fixture(scope="session")
def column_id() -> str:
    value = os.getenv("YOUGILE_COLUMN_ID")
    if not value:
        pytest.fail("YOUGILE_COLUMN_ID не указан в .env")
    return value


@pytest.fixture(scope="session")
def api_session() -> Iterator[requests.Session]:
    token = os.getenv("YOUGILE_TOKEN")
    if not token:
        pytest.fail("YOUGILE_TOKEN не указан в .env")

    session = requests.Session()
    session.headers.update({
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
    })

    yield session
    session.close()


# ==========================================
# UI FIXTURES
# ==========================================


@pytest.fixture
def driver() -> Iterator[WebDriver]:
    browser = webdriver.Chrome()

    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def authorized_driver(
    driver: WebDriver,
    demo_pause: Callable[[float], None],
) -> WebDriver:
    email = os.getenv("YOUGILE_UI_LOGIN")
    password = os.getenv("YOUGILE_UI_PASSWORD")

    if not email:
        pytest.fail("YOUGILE_UI_LOGIN не указан в .env")

    if not password:
        pytest.fail("YOUGILE_UI_PASSWORD не указан в .env")

    login_page = LoginPage(driver)

    with allure.step("Открыть страницу авторизации"):
        login_page.open()
        demo_pause()

    with allure.step("Авторизоваться в YouGile"):
        login_page.login(email, password)

    WebDriverWait(driver, 30).until(
        EC.visibility_of_element_located(
            (
                By.CSS_SELECTOR,
                '[data-testid="profile-menu-item"]',
            )
        )
    )

    demo_pause(3)

    return driver
