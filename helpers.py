"""Вспомогательные функции: генерация тестовых данных и запросы к API."""

import random
import string

import requests

from data import (
    COURIER_DATA_LENGTH,
    COURIER_DELETE_URL,
    COURIER_LOGIN_URL,
    COURIER_URL,
    ORDER_CANCEL_URL,
    ORDER_PAYLOAD,
    ORDERS_URL,
    REQUEST_TIMEOUT,
)


def generate_random_string(length):
    """Возвращает случайную строку из строчных букв латинского алфавита."""
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for _ in range(length))


def generate_courier_payload():
    """Возвращает тело запроса на создание курьера со случайными логином, паролем и именем."""
    return {
        "login": generate_random_string(COURIER_DATA_LENGTH),
        "password": generate_random_string(COURIER_DATA_LENGTH),
        "firstName": generate_random_string(COURIER_DATA_LENGTH),
    }


def build_order_payload(colors=None):
    """Возвращает тело запроса на создание заказа.

    Если colors не передан, поле color в тело запроса не попадает.
    """
    payload = dict(ORDER_PAYLOAD)
    if colors is not None:
        payload["color"] = colors
    return payload


def create_courier(payload):
    """Отправляет запрос на создание курьера и возвращает ответ."""
    return requests.post(COURIER_URL, json=payload, timeout=REQUEST_TIMEOUT)


def login_courier(payload):
    """Отправляет запрос на авторизацию курьера и возвращает ответ."""
    return requests.post(COURIER_LOGIN_URL, json=payload, timeout=REQUEST_TIMEOUT)


def get_courier_id(login, password):
    """Возвращает id курьера по логину и паролю или None, если авторизоваться не удалось."""
    response = login_courier({"login": login, "password": password})
    if response.status_code == 200:
        return response.json()["id"]
    return None


def delete_courier(courier_id):
    """Отправляет запрос на удаление курьера и возвращает ответ."""
    url = COURIER_DELETE_URL.format(courier_id=courier_id)
    return requests.delete(url, timeout=REQUEST_TIMEOUT)


def delete_courier_by_credentials(courier_data):
    """Удаляет курьера по его логину и паролю, если он существует на стенде."""
    courier_id = get_courier_id(courier_data["login"], courier_data["password"])
    if courier_id is not None:
        delete_courier(courier_id)


def create_order(payload):
    """Отправляет запрос на создание заказа и возвращает ответ."""
    return requests.post(ORDERS_URL, json=payload, timeout=REQUEST_TIMEOUT)


def get_orders(params=None):
    """Отправляет запрос на получение списка заказов и возвращает ответ."""
    return requests.get(ORDERS_URL, params=params, timeout=REQUEST_TIMEOUT)


def cancel_order(track):
    """Отправляет запрос на отмену заказа по его номеру и возвращает ответ."""
    return requests.put(ORDER_CANCEL_URL, json={"track": track}, timeout=REQUEST_TIMEOUT)
