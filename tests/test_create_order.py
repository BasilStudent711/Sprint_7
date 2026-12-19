import allure
import pytest

from helpers import build_order_payload, create_order


@allure.feature("Заказы")
@allure.story("Создание заказа")
class TestCreateOrder:

    @allure.title("Заказ можно создать с разными вариантами цвета")
    @pytest.mark.parametrize(
        "colors",
        [
            pytest.param(["BLACK"], id="black"),
            pytest.param(["GREY"], id="grey"),
            pytest.param(["BLACK", "GREY"], id="black_and_grey"),
            pytest.param(None, id="without_color"),
        ],
    )
    def test_create_order_with_colors(self, created_orders, colors):
        payload = build_order_payload(colors)

        with allure.step("Отправляем запрос на создание заказа"):
            response = create_order(payload)

        with allure.step("Проверяем код ответа и что в теле есть track"):
            assert response.status_code == 201
            body = response.json()
            assert "track" in body
            created_orders.append(body["track"])
