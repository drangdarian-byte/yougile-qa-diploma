import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.projects_page import ProjectsPage


@pytest.mark.ui
@allure.feature("Проекты")
@allure.story("Открытие существующего проекта")
@allure.title("UI-02: открытие проекта Skypro QA Diploma")
def test_open_existing_project(
    authorized_driver: WebDriver,
    project_id: str,
) -> None:
    projects_page = ProjectsPage(authorized_driver)

    with allure.step("Найти учебный проект"):
        project_title = projects_page.get_project_title(project_id)

        assert "Skypro QA Diploma" in project_title

    with allure.step("Открыть учебный проект"):
        projects_page.open_project(project_id)

    with allure.step("Проверить заголовок проекта"):
        opened_project_title = (
            projects_page.get_opened_project_title()
        )

        assert opened_project_title == (
            'Проект “Skypro QA Diploma”'
        ), "Открылся другой проект"
