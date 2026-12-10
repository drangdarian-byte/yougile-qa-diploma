import uuid

import allure
import pytest
import requests
from selenium.webdriver.remote.webdriver import WebDriver

from pages.boards_page import BoardsPage
from pages.projects_page import ProjectsPage
from pages.tasks_page import TasksPage


@pytest.mark.ui
@allure.feature("Задачи")
@allure.story("Открытие карточки задачи")
@allure.title("UI-04: открытие карточки собственной тестовой задачи")
def test_open_existing_task(
    authorized_driver: WebDriver,
    project_id: str,
    board_id: str,
    column_id: str,
    api_session: requests.Session,
    api_url: str,
) -> None:
    task_title = f"DIPLOMA-UI-OPEN-{uuid.uuid4().hex[:8]}"
    task_id = None

    try:
        with allure.step("Создать временную задачу через API"):
            response = api_session.post(
                f"{api_url}/tasks",
                json={
                    "title": task_title,
                    "columnId": column_id,
                },
                timeout=15,
            )

            assert response.status_code == 201, (
                f"Не удалось создать задачу: {response.text}"
            )

            task_id = response.json().get("id")

            assert task_id, "API не вернул ID созданной задачи"

        with allure.step("Получить созданную задачу и проверить данные"):
            get_response = api_session.get(
                f"{api_url}/tasks/{task_id}",
                timeout=15,
            )

            assert get_response.status_code == 200

            task = get_response.json()

            assert task["id"] == task_id
            assert task["title"] == task_title
            assert task["columnId"] == column_id
            assert task["completed"] is False

        projects_page = ProjectsPage(authorized_driver)
        boards_page = BoardsPage(authorized_driver)
        tasks_page = TasksPage(authorized_driver)

        with allure.step("Открыть учебный проект"):
            projects_page.open_project(project_id)

        with allure.step("Открыть доску проекта"):
            boards_page.open_board(board_id)

        with allure.step("Найти и открыть тестовую задачу"):
            tasks_page.open_task(task_title)

        with allure.step("Проверить карточку задачи"):
            opened_title = tasks_page.get_opened_task_title(task_id)

            assert opened_title == task_title, (
                f"Ожидали '{task_title}', получили '{opened_title}'"
            )

    finally:
        if task_id:
            with allure.step("Удалить временную задачу"):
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
