from collections.abc import Callable

import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.boards_page import BoardsPage
from pages.projects_page import ProjectsPage
from pages.tasks_page import TasksPage


@pytest.mark.ui
@allure.feature("Задачи")
@allure.story("Открытие существующей задачи")
@allure.title("UI-04: открытие карточки задачи")
def test_open_existing_task(
    authorized_driver: WebDriver,
    project_id: str,
    board_id: str,
    demo_pause: Callable[[float], None],
) -> None:
    task_id = "f4fe7b2f-48da-41f2-95fd-7e3b48281004"
    task_title = "DIPLOMA-API-005 | Задача обновлена"

    projects_page = ProjectsPage(authorized_driver)
    boards_page = BoardsPage(authorized_driver)
    tasks_page = TasksPage(authorized_driver)

    with allure.step("Открыть учебный проект"):
        projects_page.open_project(project_id)
        demo_pause(2)

    with allure.step("Открыть доску проекта"):
        boards_page.open_board(board_id)
        demo_pause(2)

    with allure.step("Открыть существующую задачу"):
        tasks_page.open_task(task_title)
        demo_pause(3)

    with allure.step("Проверить подробную карточку задачи"):
        opened_title = tasks_page.get_opened_task_title(task_id)

        assert opened_title == task_title, (
            f"Ожидали '{task_title}', получили '{opened_title}'"
        )

        demo_pause(5)
