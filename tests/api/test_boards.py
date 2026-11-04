
import allure
import pytest
import requests


@pytest.mark.api
@allure.feature("Доски")
@allure.story("Получение списка досок проекта")
@allure.title("API-03: получение досок проекта")
def test_get_project_boards(
    api_session: requests.Session,
    api_url: str,
    project_id: str,
    board_id: str,
) -> None:
    with allure.step("Получить список досок проекта"):
        response = api_session.get(
            f"{api_url}/boards",
            params={"projectId": project_id},
            timeout=15,
        )

    with allure.step("Проверить HTTP-статус"):
        assert response.status_code == 200

    with allure.step("Проверить наличие нужной доски"):
        body = response.json()

        assert isinstance(body["content"], list)

        board = next(
            (
                item for item in body["content"]
                if item["id"] == board_id
            ),
            None,
        )

        assert board is not None, "Доска проекта не найдена"
        assert board["title"] == "Новая доска"
