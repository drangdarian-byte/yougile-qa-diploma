import uuid
from collections.abc import Callable

import allure
import pytest
import requests
from selenium.webdriver.remote.webdriver import WebDriver

from pages.boards_page import BoardsPage
from pages.projects_page import ProjectsPage
from pages.tasks_page import TasksPage


@pytest.mark.ui
@allure.feature("Задачи")
@allure.story("Создание новой задачи")
@allure.title("UI-05: создание задачи с очисткой данных")
def test_create_task_via_ui(
    authorized_driver: WebDriver,
    project_id: str,
    board_id: str,
    column_id: str,
    api_session: requests.Session,
    api_url: str,
    demo_pause: Callable[[float], None],
) -> None:
    task_title = f"DIPLOMA-UI-AUTO-{uuid.uuid4().hex}"
    tasks_page = TasksPage(authorized_driver)
    projects_page = ProjectsPage(authorized_driver)
    boards_page = BoardsPage(authorized_driver)

    creation_attempted = False

    try:
        with allure.step("Открыть учебный проект"):
            projects_page.open_project(project_id)
            demo_pause(2)

        with allure.step("Открыть доску проекта"):
            boards_page.open_board(board_id)
            demo_pause(2)

        with allure.step("Создать новую задачу"):
            creation_attempted = True
            tasks_page.create_task(
                column_id=column_id,
                task_title=task_title,
            )
            demo_pause(3)

        with allure.step("Проверить появление задачи в колонке"):
            assert tasks_page.is_task_visible(
                column_id=column_id,
                task_title=task_title,
            ), f"Задача '{task_title}' не появилась в колонке"

            demo_pause(5)

    finally:
        if creation_attempted:
            with allure.step("Найти созданную задачу через API"):
                response = api_session.get(
                    f"{api_url}/tasks",
                    params={"columnId": column_id},
                    timeout=15,
                )
                assert response.status_code == 200

                matches = [
                    task
                    for task in response.json()["content"]
                    if task.get("title") == task_title
                    and task.get("columnId") == column_id
                    and task.get("deleted") is not True
                ]

                assert len(matches) == 1, (
                    "Не удалось однозначно определить "
                    "созданную тестовую задачу"
                )

                task_id = matches[0]["id"]

            with allure.step("Удалить созданную задачу через API"):
                delete_response = api_session.put(
                    f"{api_url}/tasks/{task_id}",
                    json={"deleted": True},
                    timeout=15,
                )
                assert delete_response.status_code == 200

            with allure.step("Проверить удаление задачи"):
                check_response = api_session.get(
                    f"{api_url}/tasks/{task_id}",
                    timeout=15,
                )

                assert check_response.status_code == 200
                assert check_response.json()["deleted"] is True
