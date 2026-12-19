# Sprint_7 — API-тесты для учебного сервиса «Яндекс Самокат»

Автотесты на pytest для четырёх ручек API:

- `POST /api/v1/courier` — создание курьера;
- `POST /api/v1/courier/login` — логин курьера;
- `POST /api/v1/orders` — создание заказа;
- `GET /api/v1/orders` — получение списка заказов.

Документация API: <https://qa-scooter.praktikum-services.ru/docs/>

## Структура проекта

```
Sprint_7/
├── conftest.py                       # фикстуры: создание и удаление тестовых данных
├── data.py                           # адреса ручек, тестовые данные, тексты ошибок
├── helpers.py                        # генераторы данных и обёртки над запросами
├── pytest.ini                        # настройки pytest и запуск сбора Allure-результатов
├── requirements.txt                  # зависимости проекта
├── tests/
│   ├── test_create_courier.py        # ручка «Создание курьера»
│   ├── test_login_courier.py         # ручка «Логин курьера»
│   ├── test_create_order.py          # ручка «Создание заказа»
│   └── test_get_orders.py            # ручка «Список заказов»
└── allure-results/                   # результаты прогона для Allure-отчёта
```

## Установка и запуск

```bash
pip install -r requirements.txt
pytest
```

В каждом тесте проверяются код ответа и тело ответа. Тестовые данные создаются
перед тестом и удаляются после него: курьеры удаляются через `DELETE /api/v1/courier/:id`,
заказы отменяются через `PUT /api/v1/orders/cancel`.

## Allure-отчёт

Результаты прогона складываются в папку `allure-results` (задано в `pytest.ini`).
Чтобы собрать отчёт и открыть его в браузере, нужен установленный
[Allure Commandline](https://allurereport.org/docs/install/) и запущенная Java.

Собрать и открыть отчёт:

```bash
allure serve allure-results
```

Или собрать статический отчёт в папку `allure-report` и открыть его:

```bash
allure generate allure-results -o allure-report --clean
allure open allure-report
```

## Особенности тестового стенда

- При попытке создать курьера с уже занятым логином API возвращает `409` с сообщением
  «Этот логин уже используется. Попробуйте другой.» (в документации указан `400`).
- Если в запросе на логин поле `password` отсутствует совсем, стенд не возвращает `400`,
  а уходит в таймаут и отдаёт `504 Service unavailable`. Поэтому обязательность пароля
  проверяется пустым значением пароля — API отвечает `400` «Недостаточно данных для входа».

