from selenium.common.exceptions import (
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class TasksPage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_task(self, task_title: str) -> None:
        task_locator = (
            By.XPATH,
            "//div[@data-testid='board-task-title']"
            f"[.//span[normalize-space()='{task_title}']]",
        )

        show_more_locator = (
            By.XPATH,
            "//div[@role='button']"
            "[.//span[starts-with("
            "translate(normalize-space(), 'ёЁ', 'еЕ'), "
            "'Показать еще')]]",
        )

        column_locator = (
            By.CSS_SELECTOR,
            '[data-testid="board-column"]',
        )

        column = self.wait.until(
            EC.visibility_of_element_located(column_locator)
        )

        for attempt in range(30):
            tasks = column.find_elements(*task_locator)

            for task in tasks:
                try:
                    if task.is_displayed():
                        self.driver.execute_script(
                            "arguments[0].scrollIntoView("
                            "{block: 'center'});",
                            task,
                        )
                        self.wait.until(
                            EC.element_to_be_clickable(task_locator)
                        ).click()
                        return
                except (
                    StaleElementReferenceException,
                    TimeoutException,
                ):
                    continue

            more_buttons = column.find_elements(
                *show_more_locator
            )

            for button in more_buttons:
                try:
                    if button.is_displayed():
                        button.click()
                        break
                except StaleElementReferenceException:
                    continue

            scroll_containers = column.find_elements(
                By.CSS_SELECTOR,
                ".ps",
            )

            if scroll_containers:
                container = scroll_containers[-1]

                self.driver.execute_script(
                    """
                    arguments[0].scrollTop +=
                        arguments[0].clientHeight * 0.8;
                    """,
                    container,
                )

            else:
                self.driver.execute_script(
                    "arguments[0].scrollTop += 400;",
                    column,
                )

        self.driver.save_screenshot(
            "task_open_debug.png"
        )

        raise AssertionError(
            f"Не удалось найти задачу: {task_title}"
        )

    def get_opened_task_title(self, task_id: str) -> str:
        locator = (
            By.XPATH,
            f'//div[@data-ui="task-header-bottom:{task_id}"]'
            "/ancestor::div[contains(@class, 'px-16')][1]"
            "//span[contains(@class, 'font-semibold')]",
        )

        title = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        return title.text.strip()

    def create_task(
        self,
        column_id: str,
        task_title: str,
    ) -> None:
        column_locator = (
            By.CSS_SELECTOR,
            '[data-testid="board-column"]'
            f'[data-column-id="{column_id}"]',
        )

        column = self.wait.until(
            EC.visibility_of_element_located(column_locator)
        )

        add_button = column.find_element(
            By.CSS_SELECTOR,
            '[data-testid="link-button-new"]',
        )

        add_button.click()

        task_input = self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.CSS_SELECTOR,
                    '[data-testid="board-task-input-name"]',
                )
            )
        )

        task_input.send_keys(task_title)
        task_input.send_keys(Keys.ENTER)

    
    def is_task_visible(self, column_id: str, task_title: str) -> bool:
        from selenium.common.exceptions import TimeoutException
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait

        locator = (
            By.CSS_SELECTOR,
            f'[data-testid="board-column"][data-column-id="{column_id}"] '
            '[data-testid="board-task-title"]',
        )

        def task_found(driver):
            return driver.execute_script(
                """
                const elements = document.querySelectorAll(arguments[0]);
                const expected = arguments[1];

                return Array.from(elements).some(
                    element => element.textContent.trim() === expected
                );
                """,
                locator[1],
                task_title,
            )

        try:
            return bool(
                WebDriverWait(self.driver, 15, poll_frequency=0.3)
                .until(task_found)
            )
        except TimeoutException:
            return False

