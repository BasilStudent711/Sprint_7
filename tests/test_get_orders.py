import allure

from helpers import get_orders


@allure.feature("Заказы")
@allure.story("Список заказов")
class TestGetOrders:

    @allure.title("В теле ответа возвращается список заказов")
    def test_get_orders_returns_orders_list(self):
        with allure.step("Отправляем запрос на получение списка заказов"):
            response = get_orders(params={"limit": 10, "page": 0})

        with allure.step("Проверяем код ответа и что в теле есть список заказов"):
            assert response.status_code == 200
            body = response.json()
            assert "orders" in body
            assert isinstance(body["orders"], list)
