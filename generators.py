"""Генераторы тестовых данных."""

import random
import string

from data import COURIER_DATA_LENGTH, ORDER_PAYLOAD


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


def generate_order_payload(extra_fields=None):
    """Возвращает тело запроса на создание заказа.

    extra_fields добавляются к базовому телу запроса, например поле color.
    Если extra_fields не передан, тело запроса остаётся без поля color.
    """
    payload = dict(ORDER_PAYLOAD)
    payload.update(extra_fields or {})
    return payload
