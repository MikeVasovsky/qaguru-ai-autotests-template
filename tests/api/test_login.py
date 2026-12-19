import allure
import pytest

from tests.support.asserts import assert_status

pytestmark = [allure.epic("BookShelf API"), allure.feature("Вход")]


@allure.title("Вход: пароль из 8 символов - статус ok")
@pytest.mark.req("BS-12")
def test_login_password_min_length_accepted(api):
    response = api.login(username="autotest", password="12345678")

    assert_status(response, 200)
    with allure.step("Проверить статус ok"):
        assert response.json()["status"] == "ok"
