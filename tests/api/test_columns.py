
import allure
import pytest
import requests


@pytest.mark.api
@allure.feature("Колонки")
@allure.story("Получение колонок доски")
@allure.title("API-04: получение списка колонок")
def test_get_board_columns(
    api_session: requests.Session,
    api_url: str,
    board_id: str,
    column_id: str,
) -> None:
    with allure.step("Отправить запрос на получение колонок"):
        response = api_session.get(
            f"{api_url}/columns",
            params={"boardId": board_id},
            timeout=15,
        )

    with allure.step("Проверить HTTP-статус 200"):
        assert response.status_code == 200

    with allure.step("Проверить наличие тестовой колонки"):
        body = response.json()

        assert isinstance(body["content"], list)

        column = next(
            (
                item for item in body["content"]
                if item["id"] == column_id
            ),
            None,
        )

        assert column is not None, "Колонка не найдена"
        assert column["title"] == "Новая колонка"
        assert column["boardId"] == board_id
