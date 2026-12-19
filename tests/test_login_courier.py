import allure

from data import COURIER_DATA_LENGTH, ErrorMessages
from helpers import generate_random_string, login_courier


@allure.feature("Курьеры")
@allure.story("Логин курьера")
class TestLoginCourier:

    @allure.title("Курьер может авторизоваться")
    def test_login_courier_success(self, courier):
        with allure.step("Отправляем запрос на авторизацию курьера"):
            response = login_courier({"login": courier["login"], "password": courier["password"]})

        with allure.step("Проверяем код ответа и что в теле вернулся id"):
            assert response.status_code == 200
            assert response.json()["id"] == courier["id"]

    @allure.title("Авторизация без логина возвращает ошибку")
    def test_login_courier_without_login_returns_error(self):
        payload = {"password": generate_random_string(COURIER_DATA_LENGTH)}

        with allure.step("Отправляем запрос на авторизацию без логина"):
            response = login_courier(payload)

        with allure.step("Проверяем код и тело ответа"):
            assert response.status_code == 400
            assert response.json()["message"] == ErrorMessages.COURIER_LOGIN_INSUFFICIENT_DATA

    @allure.title("Авторизация с пустым паролем возвращает ошибку")
    def test_login_courier_with_empty_password_returns_error(self, courier):
        # Если не передать поле password совсем, стенд не отвечает 400,
        # а уходит в таймаут и возвращает 504 Service unavailable.
        # Поэтому обязательность пароля проверяем пустым значением.
        with allure.step("Отправляем запрос на авторизацию с пустым паролем"):
            response = login_courier({"login": courier["login"], "password": ""})

        with allure.step("Проверяем код и тело ответа"):
            assert response.status_code == 400
            assert response.json()["message"] == ErrorMessages.COURIER_LOGIN_INSUFFICIENT_DATA

    @allure.title("Авторизация с неверным паролем возвращает ошибку")
    def test_login_courier_with_wrong_password_returns_error(self, courier):
        payload = {
            "login": courier["login"],
            "password": generate_random_string(COURIER_DATA_LENGTH),
        }

        with allure.step("Отправляем запрос на авторизацию с неверным паролем"):
            response = login_courier(payload)

        with allure.step("Проверяем код и тело ответа"):
            assert response.status_code == 404
            assert response.json()["message"] == ErrorMessages.COURIER_ACCOUNT_NOT_FOUND

    @allure.title("Авторизация под несуществующим пользователем возвращает ошибку")
    def test_login_courier_with_nonexistent_login_returns_error(self):
        payload = {
            "login": generate_random_string(COURIER_DATA_LENGTH),
            "password": generate_random_string(COURIER_DATA_LENGTH),
        }

        with allure.step("Отправляем запрос на авторизацию под несуществующим пользователем"):
            response = login_courier(payload)

        with allure.step("Проверяем код и тело ответа"):
            assert response.status_code == 404
            assert response.json()["message"] == ErrorMessages.COURIER_ACCOUNT_NOT_FOUND
