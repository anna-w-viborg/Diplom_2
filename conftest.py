import pytest
import requests
import allure
from Diplom_2.generator import Generator
from Diplom_2.urls import Urls



@pytest.fixture()
def user_creation():
    with allure.step('Генерация данных для создания пользователя'):
        email = Generator.email_generate(10)
        password = Generator.password_generate(10)
        name = Generator.name_generate(10)
    with allure.step('Создание словаря для подставления в тело запроса создания пользователя'):
        creation_body = {"email": email, "password": password, "name": name}
    yield creation_body
    with allure.step('Создание словаря для подставления в тело запроса авторизации пользователя'):
        login_body = {"email": email, "password": password}
    with allure.step('Получение токена доступа для пользователя'):
        response = requests.post(f'{Urls.BASE_URL}{Urls.USER_LOGIN}', json=login_body)
        token = response.json().get("accessToken")
    with allure.step('Удаление созданного пользователя после проведенного теста'):
        requests.delete(f'{Urls.BASE_URL}{Urls.USER_DELETE}', headers={"Authorization": f"Bearer {token}"})


@pytest.fixture()
def user_authorization():
    with allure.step('Генерация данных для создания пользователя'):
        email = Generator.email_generate(10)
        password = Generator.password_generate(10)
        name = Generator.name_generate(10)
    with allure.step('Создание словаря для подставления в тело запроса создания пользователя'):
        creation_body = {"email": email, "password": password, "name": name}
    with allure.step('Отправка запроса на создание пользователя'):
        response = requests.post(f'{Urls.BASE_URL}{Urls.USER_CREATION}', json=creation_body)
    with allure.step('Создание словаря для подставления в тело запроса авторизации пользователя'):
        login_body = {"email": email, "password": password}
        yield login_body
    with allure.step('Удаление созданного пользователя после проведенного теста'):
        response = requests.post(f'{Urls.BASE_URL}{Urls.USER_LOGIN}', json=login_body)
        token = response.json().get("accessToken")
        requests.delete(f'{Urls.BASE_URL}{Urls.USER_DELETE}', headers={"Authorization": f"Bearer {token}"}









