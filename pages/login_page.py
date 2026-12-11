from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    URL = "https://ru.yougile.com/team/settings-account"
    PROFILE_LOCATOR = (
        By.CSS_SELECTOR,
        '[data-testid="profile-menu-item"]',
    )

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open(self) -> None:
        self.driver.get(self.URL)

    def login(self, email: str, password: str) -> None:
        fields = self.wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, "input")
            )
        )

        email_field = next(
            field for field in fields
            if field.get_attribute("type") in ("email", "text")
        )

        password_field = self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "input[type='password']")
            )
        )

        email_field.clear()
        email_field.send_keys(email)

        password_field.clear()
        password_field.send_keys(password)

        login_button = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//div[@role='button'][.//div[normalize-space()='Войти']]",
                )
            )
        )

        login_button.click()

    def _get_profile(self) -> WebElement:
        return self.wait.until(
            EC.visibility_of_element_located(self.PROFILE_LOCATOR)
        )

    def wait_for_profile(self) -> None:
        self._get_profile()

    def get_profile_text(self) -> str:
        return self._get_profile().text.strip()
