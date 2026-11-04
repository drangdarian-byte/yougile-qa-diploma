from collections.abc import Callable

import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.boards_page import BoardsPage
from pages.projects_page import ProjectsPage


@pytest.mark.ui
@allure.feature("Доски")
@allure.story("Открытие доски проекта")
@allure.title("UI-03: открытие доски и проверка колонки")
def test_open_board_and_check_column(
    authorized_driver: WebDriver,
    project_id: str,
    board_id: str,
    column_id: str,
    demo_pause: Callable[[float], None],
) -> None:
    projects_page = ProjectsPage(authorized_driver)
    boards_page = BoardsPage(authorized_driver)

    with allure.step("Открыть учебный проект"):
        projects_page.open_project(project_id)
        demo_pause(2)

    with allure.step("Открыть доску проекта"):
        boards_page.open_board(board_id)
        demo_pause(3)

    with allure.step("Проверить отображение колонки"):
        column_title = boards_page.get_column_title(column_id)

        assert column_title == "Новая колонка", (
            f"Ожидали 'Новая колонка', получили '{column_title}'"
        )

        demo_pause(5)
