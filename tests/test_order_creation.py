import allure
import pytest
import requests
from Diplom_2.conftest import *
from Diplom_2.urls import Urls
from Diplom_2.data import DataFor

class TestOrderCreation:

    @allure.title('Тест создания заказа с авторизацией с пререданными ингредиентами')
    @allure.description('Проверка, что если авторизованный пользователь оформляет заказ с указанием ингредиентов в теле запроса, заказ оформляется')
    def test_order_creation_with_authorization(self, user_authorization):
        with allure.step('Отправка запроса на авторизацию пользователя'):
            response = requests.post(f'{Urls.BASE_URL}{Urls.USER_LOGIN}', json=user_authorization)
        with allure.step('Получение токена пользователя'):
            token = response.json().get("accessToken")
        with allure.step('Переходим к созданию заказа'):
            headers = {"Authorization": f"Bearer {token}"}
            response = requests.post(f'{Urls.BASE_URL}{Urls.ORDER_CREATION}', json=DataFor.ing_for_order, headers=headers)
        with allure.step('Проверка статуса ответа'):
            assert response.status_code == 200
            assert "order" in response.json()

    @allure.title('Тест создание заказа без авторизации')
    @allure.description('Проверка, что невозможно создать заказ, не будучи авторизованным пользователем')
    def test_order_creation_without_authorization(self):
        with allure.step('Отправка запроса на создание заказа'):
            response = requests.post(f'{Urls.BASE_URL}{Urls.ORDER_CREATION}', json=DataFor.ing_for_order)
        with allure.step('Проверка статуса ответа'):
            assert response.status_code == 401
            assert response.json() == DataFor.UN_AUTHORIZED

    @allure.title('Тест создание заказа без ингредиентов')
    @allure.description('Проверка, что при попытке создания заказа без ингредиентов в ответ приходит ошибка')
    def test_order_creation_without_ingredients(self, user_authorization):
        with allure.step('Отправление запроса для авторизации пользователя'):
            response = requests.post(f'{Urls.BASE_URL}{Urls.USER_LOGIN}', json=user_authorization)
        with allure.step('Получение токена пользователя'):
            token = response.json().get("accessToken")
        with allure.step('Пытаемся оформить заказ без ингредиентов'):
            headers = {"Authorization": f"Bearer {token}"}
            response = requests.post(f'{Urls.BASE_URL}{Urls.ORDER_CREATION}', json=DataFor.ing_empty, headers=headers)
        with allure.step('Проверка статуса ответа'):
            assert response.status_code == 400
            assert response.json() == DataFor.NONE_INGREDIENTS

    @allure.title('Тест создания заказов с неверным id ингредиентов')
    @allure.description('Проверка, что при передаче в тело запроса ингредиентов с неверным id всплывает ошибка')
    def test_order_creation_with_the_wrong_id_ingredients(self, user_authorization):
        with allure.step('Отправка запроса на авторизацию пользователя'):
            response = requests.post(f'{Urls.BASE_URL}{Urls.USER_LOGIN}', json=user_authorization)
        with allure.step('Получения токена доступа пользователя'):
            token = response.json().get("accessToken")
        with allure.step('Переходим к созданию заказа'):
            headers = {"Authorization": f"Bearer {token}"}
            response = requests.post(f'{Urls.BASE_URL}{Urls.ORDER_CREATION}', json=DataFor.ing_wrong, headers=headers)
        with allure.step('Проверка статуса ответа'):
            assert response.status_code == 500