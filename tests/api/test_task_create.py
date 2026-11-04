import uuid

import allure
import pytest
import requests


@pytest.mark.api
@allure.feature("Задачи")
@allure.story("Создание задачи")
@allure.title("API-05: создание задачи с очисткой данных")
def test_create_task(
    api_session: requests.Session,
    api_url: str,
    column_id: str,
) -> None:
    task_title = f"DIPLOMA-AUTO-{uuid.uuid4().hex[:8]}"
    task_id = None

    try:
        with allure.step("Создать новую задачу"):
            response = api_session.post(
                f"{api_url}/tasks",
                json={
                    "title": task_title,
                    "columnId": column_id,
                },
                timeout=15,
            )

            assert response.status_code == 201

            task_id = response.json()["id"]
            assert task_id

        with allure.step("Получить созданную задачу"):
            get_response = api_session.get(
                f"{api_url}/tasks/{task_id}",
                timeout=15,
            )

            assert get_response.status_code == 200

        with allure.step("Проверить данные задачи"):
            task = get_response.json()

            assert task["id"] == task_id
            assert task["title"] == task_title
            assert task["columnId"] == column_id
            assert task["completed"] is False

    finally:
        if task_id:
            with allure.step("Удалить тестовую задачу"):
                delete_response = api_session.put(
                    f"{api_url}/tasks/{task_id}",
                    json={"deleted": True},
                    timeout=15,
                )

                assert delete_response.status_code == 200

                check_response = api_session.get(
                    f"{api_url}/tasks/{task_id}",
                    timeout=15,
                )

                assert check_response.status_code == 200
                assert check_response.json()["deleted"] is True
