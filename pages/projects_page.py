from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class ProjectsPage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def get_project_title(self, project_id: str) -> str:
        locator = (
            By.CSS_SELECTOR,
            f'[data-testid="project-item"][data-itemid="{project_id}"]',
        )

        project = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        return project.text.strip()

    def open_project(self, project_id: str) -> None:
        locator = (
            By.CSS_SELECTOR,
            f'[data-testid="project-item"][data-itemid="{project_id}"]',
        )

        project = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        project.click()

    def get_opened_project_title(self) -> str:
        locator = (
            By.CSS_SELECTOR,
            '[data-testid="project-name-upper-panel"]',
        )

        header = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        return header.text.strip()
