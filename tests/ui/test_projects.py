from collections.abc import Callable

import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.projects_page import ProjectsPage


@pytest.mark.ui
@allure.feature("Проекты")
@allure.story("Открытие существующего проекта")
@allure.title("UI-02: открытие проекта Skypro QA Diploma")
def test_open_existing_project(
    authorized_driver: WebDriver,
    project_id: str,
    demo_pause: Callable[[float], None],
) -> None:
    projects_page = ProjectsPage(authorized_driver)

    with allure.step("Найти учебный проект"):
        project = projects_page.get_project(project_id)

        assert "Skypro QA Diploma" in project.text
        demo_pause(2)

    with allure.step("Открыть учебный проект"):
        projects_page.open_project(project_id)
        demo_pause(2)

    with allure.step("Проверить заголовок проекта"):
        header = WebDriverWait(authorized_driver, 20).until(
            EC.visibility_of_element_located(
                (
                    By.CSS_SELECTOR,
                    '[data-testid="project-name-upper-panel"]',
                )
            )
        )

        assert header.text.strip() == (
            'Проект “Skypro QA Diploma”'
        ), "Открылся другой проект"

        demo_pause(5)
