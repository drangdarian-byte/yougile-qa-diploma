import uuid

import allure
import pytest
import requests


@pytest.mark.api
@allure.feature("Задачи")
@allure.story("Изменение задачи")
@allure.title("API-07: изменение задачи с очисткой данных")
def test_update_task(
    api_session: requests.Session,
    api_url: str,
    column_id: str,
) -> None:
    task_title = f"DIPLOMA-UPDATE-{uuid.uuid4().hex[:8]}"
    updated_title = f"{task_title}-EDITED"
    task_id = None

    try:
        with allure.step("Создать отдельную тестовую задачу"):
            create_response = api_session.post(
                f"{api_url}/tasks",
                json={
                    "title": task_title,
                    "columnId": column_id,
                },
                timeout=15,
            )

            assert create_response.status_code == 201

            task_id = create_response.json()["id"]
            assert task_id

        with allure.step("Изменить название и статус задачи"):
            update_response = api_session.put(
                f"{api_url}/tasks/{task_id}",
                json={
                    "title": updated_title,
                    "completed": True,
                },
                timeout=15,
            )

            assert update_response.status_code == 200

        with allure.step("Получить обновлённую задачу"):
            get_response = api_session.get(
                f"{api_url}/tasks/{task_id}",
                timeout=15,
            )

            assert get_response.status_code == 200

        with allure.step("Проверить сохранённые изменения"):
            task = get_response.json()

            assert task["id"] == task_id
            assert task["title"] == updated_title
            assert task["completed"] is True
            assert task["columnId"] == column_id

    finally:
        if task_id:
            with allure.step("Удалить тестовую задачу"):
                delete_response = api_session.put(
                    f"{api_url}/tasks/{task_id}",
                    json={"deleted": True},
                    timeout=15,
                )

                assert delete_response.status_code == 200, (
                    "Не удалось удалить тестовую задачу"
                )

                check_response = api_session.get(
                    f"{api_url}/tasks/{task_id}",
                    timeout=15,
                )

                assert check_response.status_code == 200
                assert check_response.json()["deleted"] is True
