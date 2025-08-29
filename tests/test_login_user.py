import pytest
import allure
import requests
from Diplom_2.conftest import *
from Diplom_2.urls import Urls
from Diplom_2.data import DataFor

class TestLoginUser:

    @allure.title('Тест логина пользователя')
    @allure.description('Проверка, что при правильной передаче обязательных полей в теле запроса происходит успешная авторизация')
    def test_login_user_positive_flow(self, user_authorization):
        with allure.step('Отправка запроса на авторизацию пользователя'):
            response = requests.post(f'{Urls.BASE_URL}{Urls.USER_LOGIN}', json=user_authorization)
        with allure.step('Получения токена доступа'):
            token = response.json().get("accessToken")
        with allure.step('Проверка успешной авторизации и наличия токена доступа в теле ответа'):
            assert response.status_code == 200
            assert "accessToken" in response.json()




    @allure.title('Тест логин с неправильным логином')
    @allure.description('Проверка, что при неправильном логине, переданном в теле запроса на авторизацию, возвращается ошибка')
    def test_login_user_wrong_login(self):
        with allure.step('Генерация данных для создания пользователя'):
            email = Generator.email_generate(10)
            password = Generator.password_generate(10)
            name = Generator.name_generate(10)
        with allure.step('Создание словаря для подставления в тело запроса создания пользователя'):
            creation_body = {"email": email, "password": password, "name": name}
        with allure.step('Отправка запроса на создание пользователя'):
            requests.post(f'{Urls.BASE_URL}{Urls.USER_CREATION}', json=creation_body)
        with allure.step('Если пользователь успешно создан, переходим к логину с неправильным логином'):
            response = requests.post(f'{Urls.BASE_URL}{Urls.USER_LOGIN}', json=DataFor.wrong_login)
        with allure.step('Проверка статуса ответа'):
            assert response.status_code == 401
            assert response.json == DataFor.WRONG_AUTHORIZATION


    @allure.title('Тест логин с неправильным паролем')
    @allure.description('Проверка, что при передаче неправильного пароля в теле запроса на авторизацию, приходит сообщение об ошибке')
    def test_login_user_wrong_password(self):
        with allure.step('Генерация данных для создания пользователя'):
            email = Generator.email_generate(10)
            password = Generator.password_generate(10)
            name = Generator.name_generate(10)
        with allure.step('Создание словаря для подставления в тело запроса создания пользователя'):
            creation_body = {"email": email, "password": password, "name": name}
        with allure.step('Отправка запроса на создание пользователя'):
            requests.post(f'{Urls.BASE_URL}{Urls.USER_CREATION}', json=creation_body)
        with allure.step('Переходим к логину с неправильным паролем'):
            response = requests.post(f'{Urls.BASE_URL}{Urls.USER_LOGIN}', json=DataFor.wrong_password)
        with allure.step('Проверка статуса ответа'):
            assert response.status_code == 401
            assert response.json == DataFor.WRONG_AUTHORIZATION

