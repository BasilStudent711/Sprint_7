import allure
import pytest

from data import ErrorMessages
from generators import generate_courier_payload
from helpers import create_courier


@allure.feature("Курьеры")
@allure.story("Создание курьера")
class TestCreateCourier:

    @allure.title("Курьера можно создать")
    def test_create_courier_success(self, created_couriers):
        payload = generate_courier_payload()
        created_couriers.append(payload)

        response = create_courier(payload)

        with allure.step("Проверяем код и тело ответа"):
            assert response.status_code == 201
            assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух курьеров с одинаковым логином")
    def test_create_courier_with_existing_login_returns_error(self, courier):
        payload = generate_courier_payload()
        payload["login"] = courier["login"]

        response = create_courier(payload)

        with allure.step("Проверяем код и тело ответа"):
            assert response.status_code == 409
            assert response.json()["message"] == ErrorMessages.COURIER_LOGIN_ALREADY_EXISTS

    @allure.title("Нельзя создать курьера без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_without_required_field_returns_error(self, missing_field):
        payload = generate_courier_payload()
        payload.pop(missing_field)

        response = create_courier(payload)

        with allure.step("Проверяем код и тело ответа"):
            assert response.status_code == 400
            assert response.json()["message"] == ErrorMessages.COURIER_CREATE_INSUFFICIENT_DATA
