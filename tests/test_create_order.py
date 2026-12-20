import allure
import pytest

from generators import generate_order_payload
from helpers import create_order


@allure.feature("Заказы")
@allure.story("Создание заказа")
class TestCreateOrder:

    @allure.title("Заказ можно создать с разными вариантами цвета")
    @pytest.mark.parametrize(
        "extra_fields",
        [
            pytest.param({"color": ["BLACK"]}, id="black"),
            pytest.param({"color": ["GREY"]}, id="grey"),
            pytest.param({"color": ["BLACK", "GREY"]}, id="black_and_grey"),
            pytest.param({}, id="without_color"),
        ],
    )
    def test_create_order_with_colors(self, created_orders, extra_fields):
        payload = generate_order_payload(extra_fields)

        response = create_order(payload)

        with allure.step("Проверяем код ответа и что в теле есть track"):
            assert response.status_code == 201
            body = response.json()
            assert "track" in body
            created_orders.append(body["track"])
