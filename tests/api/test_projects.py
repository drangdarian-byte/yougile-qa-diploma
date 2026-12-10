import allure
import pytest
import requests


@pytest.mark.api
@allure.feature("Проекты")
@allure.story("Получение проекта по ID")
@allure.title("API-02: получение существующего проекта")
def test_get_project_by_id(
    api_session: requests.Session,
    api_url: str,
    project_id: str,
) -> None:
    with allure.step("Отправить GET-запрос на получение проекта"):
        response = api_session.get(
            f"{api_url}/projects/{project_id}",
            timeout=15,
        )

    with allure.step("Проверить HTTP-статус 200"):
        assert response.status_code == 200, (
            f"Ожидали 200, получили {response.status_code}"
        )

    with allure.step("Проверить данные проекта"):
        body = response.json()

        assert body["id"] == project_id
        assert body["title"] == "Skypro QA Diploma"
        assert body.get("deleted") in (None, False)
