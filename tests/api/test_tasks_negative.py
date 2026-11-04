
import allure
import pytest
import requests


@pytest.mark.api
@allure.feature("Задачи")
@allure.story("Получение несуществующей задачи")
@allure.title("API-08: запрос несуществующей задачи")
def test_get_nonexistent_task(
    api_session: requests.Session,
    api_url: str,
) -> None:
    nonexistent_id = "00000000-0000-4000-8000-000000000000"

    with allure.step("Запросить задачу с несуществующим ID"):
        response = api_session.get(
            f"{api_url}/tasks/{nonexistent_id}",
            timeout=15,
        )

    with allure.step("Проверить HTTP-статус 404"):
        assert response.status_code == 404

    with allure.step("Проверить содержание ошибки"):
        body = response.json()

        assert body["statusCode"] == 404
        assert body["message"] == "Задача не найдена"
        assert body["error"] == "Not Found"



@pytest.mark.api
@allure.feature("Авторизация")
@allure.story("Доступ без API-токена")
@allure.title("API-09: запрет доступа без авторизации")
def test_get_projects_without_token(
    api_url: str,
) -> None:
    with allure.step("Отправить запрос без токена"):
        response = requests.get(
            f"{api_url}/projects",
            timeout=15,
        )

    with allure.step("Проверить HTTP-статус 401"):
        assert response.status_code == 401

    with allure.step("Проверить сообщение об ошибке"):
        body = response.json()

        assert body["statusCode"] == 401
        assert body["message"] == "Unauthorized"
        assert body["error"] == "Unauthorized"
