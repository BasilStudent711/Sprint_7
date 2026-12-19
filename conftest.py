"""Фикстуры: создание тестовых данных перед тестом и их удаление после него."""

import pytest

from helpers import (
    cancel_order,
    create_courier,
    delete_courier,
    delete_courier_by_credentials,
    generate_courier_payload,
    get_courier_id,
)


@pytest.fixture
def courier():
    """Создаёт уникального курьера перед тестом и удаляет его после теста."""
    payload = generate_courier_payload()
    response = create_courier(payload)
    assert response.status_code == 201, "Не удалось создать курьера для теста"

    courier_data = {**payload, "id": get_courier_id(payload["login"], payload["password"])}
    yield courier_data

    delete_courier(courier_data["id"])


@pytest.fixture
def created_couriers():
    """Хранит данные курьеров, созданных в тесте, и удаляет их после теста."""
    couriers = []
    yield couriers

    for courier_data in couriers:
        delete_courier_by_credentials(courier_data)


@pytest.fixture
def created_orders():
    """Хранит номера заказов, созданных в тесте, и отменяет их после теста."""
    tracks = []
    yield tracks

    for track in tracks:
        cancel_order(track)
