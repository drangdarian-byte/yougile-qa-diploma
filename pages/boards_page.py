from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BoardsPage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_board(self, board_id: str) -> None:
        locator = (
            By.CSS_SELECTOR,
            f'[data-tab-id="{board_id}"]',
        )

        board = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        board.click()

    def get_column_title(self, column_id: str) -> str:
        locator = (
            By.XPATH,
            '//div[@data-ui="column-header-after-title:'
            f'{column_id}"]/ancestor::span[1]',
        )

        column = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        return column.text.strip()
