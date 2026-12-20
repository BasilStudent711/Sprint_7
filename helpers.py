import allure
import requests

from data import (
    COURIER_DELETE_URL,
    COURIER_LOGIN_URL,
    COURIER_URL,
    ORDER_CANCEL_URL,
    ORDERS_URL,
    REQUEST_TIMEOUT,
)


@allure.step("Отправляем запрос на создание курьера")
def create_courier(payload):
    """Отправляет запрос на создание курьера и возвращает ответ."""
    return requests.post(COURIER_URL, json=payload, timeout=REQUEST_TIMEOUT)


@allure.step("Отправляем запрос на авторизацию курьера")
def login_courier(payload):
    """Отправляет запрос на авторизацию курьера и возвращает ответ."""
    return requests.post(COURIER_LOGIN_URL, json=payload, timeout=REQUEST_TIMEOUT)


@allure.step("Отправляем запрос на удаление курьера")
def delete_courier(courier_id):
    """Отправляет запрос на удаление курьера и возвращает ответ."""
    url = COURIER_DELETE_URL.format(courier_id=courier_id)
    return requests.delete(url, timeout=REQUEST_TIMEOUT)


@allure.step("Отправляем запрос на создание заказа")
def create_order(payload):
    """Отправляет запрос на создание заказа и возвращает ответ."""
    return requests.post(ORDERS_URL, json=payload, timeout=REQUEST_TIMEOUT)


@allure.step("Отправляем запрос на получение списка заказов")
def get_orders(params=None):
    """Отправляет запрос на получение списка заказов и возвращает ответ."""
    return requests.get(ORDERS_URL, params=params, timeout=REQUEST_TIMEOUT)


@allure.step("Отправляем запрос на отмену заказа")
def cancel_order(track):
    """Отправляет запрос на отмену заказа по его номеру и возвращает ответ."""
    return requests.put(ORDER_CANCEL_URL, json={"track": track}, timeout=REQUEST_TIMEOUT)
