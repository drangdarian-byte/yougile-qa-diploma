from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class ProjectsPage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def get_project(self, project_id: str) -> WebElement:
        locator = (
            By.CSS_SELECTOR,
            f'[data-testid="project-item"][data-itemid="{project_id}"]',
        )

        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def open_project(self, project_id: str) -> None:
        locator = (
            By.CSS_SELECTOR,
            f'[data-testid="project-item"][data-itemid="{project_id}"]',
        )

        project = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        project.click()
