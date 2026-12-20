import allure

from helpers import delete_courier, login_courier


@allure.step("Получаем id курьера по логину и паролю")
def get_courier_id(login, password):
    """Возвращает id курьера или None, если авторизоваться не удалось."""
    response = login_courier({"login": login, "password": password})
    if response.status_code == 200:
        return response.json()["id"]
    return None


@allure.step("Удаляем курьера по логину и паролю, если он есть на стенде")
def delete_courier_by_credentials(courier_data):
    """Удаляет курьера по его логину и паролю, если он существует на стенде."""
    courier_id = get_courier_id(courier_data["login"], courier_data["password"])
    if courier_id is not None:
        delete_courier(courier_id)
