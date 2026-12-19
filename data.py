"""Константы проекта: адреса ручек, тестовые данные и тексты ошибок."""

BASE_URL = "https://qa-scooter.praktikum-services.ru"

COURIER_URL = f"{BASE_URL}/api/v1/courier"
COURIER_LOGIN_URL = f"{BASE_URL}/api/v1/courier/login"
COURIER_DELETE_URL = f"{BASE_URL}/api/v1/courier/{{courier_id}}"
ORDERS_URL = f"{BASE_URL}/api/v1/orders"
ORDER_CANCEL_URL = f"{BASE_URL}/api/v1/orders/cancel"

# Таймаут одного HTTP-запроса, секунд
REQUEST_TIMEOUT = 60

# Длина случайных логина, пароля и имени курьера
COURIER_DATA_LENGTH = 10

# Тело запроса на создание заказа без поля color:
# цвет необязателен, поэтому в базовом теле его нет
ORDER_PAYLOAD = {
    "firstName": "Naruto",
    "lastName": "Uchiha",
    "address": "Konoha, 142 apt.",
    "metroStation": 4,
    "phone": "+7 800 355 35 35",
    "rentTime": 5,
    "deliveryDate": "2025-06-06",
    "comment": "Saske, come back to Konoha",
}


class ErrorMessages:
    """Тексты сообщений об ошибках, которые возвращает API."""

    COURIER_CREATE_INSUFFICIENT_DATA = "Недостаточно данных для создания учетной записи"
    COURIER_LOGIN_INSUFFICIENT_DATA = "Недостаточно данных для входа"
    COURIER_LOGIN_ALREADY_EXISTS = "Этот логин уже используется. Попробуйте другой."
    COURIER_ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
