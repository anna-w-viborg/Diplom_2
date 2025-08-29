import pytest
import allure
from Diplom_2.generator import Generator



class DataFor:


    #СОЗДАНИЕ ПОЛЬЗОВАТЕЛЯ

    #
    data_for_registration = {"email": Generator.email_generate(6), "password": Generator.password_generate(10), "name": Generator.name_generate(10)}

    data_empty_fields = [
    ({"email": Generator.email_generate(9), "password": "", "name": Generator.name_generate(10)}, "password"),
    ({"email": "", "password": Generator.password_generate(8), "name": Generator.name_generate(10)}, "email"),
    ({"email": Generator.email_generate(9), "password": Generator.password_generate(8), "name": ""}, "name"),
]

    data_empty_field = {"email": Generator.email_generate(9), "password": "", "name": Generator.name_generate(10)}
    data_none_field = {"email": Generator.email_generate(9), "name": Generator.name_generate(10)}


    wrong_login = {"email": Generator.email_generate(6), "password": password, }

    wrong_password = {"email": email, "password": Generator.password_generate(6)}

    ing_for_order = {
            "ingredients": ["61c0c5a71d1f82001bdaaa6d", "61c0c5a71d1f82001bdaaa71", "61c0c5a71d1f82001bdaaa73",
                            "61c0c5a71d1f82001bdaaa76", "61c0c5a71d1f82001bdaaa6c"]}

    ing_empty = {"ingredients": []}

    ing_wrong = {
            "ingredients": ["61c0c5a71d1f82001bdaaagh", "61c0c5a71d1f82001bdaaalk", "61c0c5a71d1f82001bdaaa11",
                            "61c0c5a71d1f82001bdaaa22", "61c0c5a71d1f82001bdaaa00"]}


    #Если пользователь существует, вернётся код ответа 403 Forbidden.
    USER_EXIST_ANSWER = {"success": False, "message": "User already exists"}

    #Если нет одного из полей, вернётся код ответа 403 Forbidden.
    NONE_FIELD = {"success": False, "message": "Email, password and name are required fields"}
    #Если при авторизации имя или пароль неверные или отсутствует одно из полей
    WRONG_AUTHORIZATION = {"success": False, "message": "email or password are incorrect"}
    NONE_INGREDIENTS = {"success": False, "message": "Ingredient ids must be provided"}
    UN_AUTHORIZED = {"success": False, "message": "You should be authorised"}


    #data_of_ingredients
    #0 : "61c0c5a71d1f82001bdaaa6d" "Флюоресцентная булка R2-D3" bun ddd
    #1 : "61c0c5a71d1f82001bdaaa6f" "Мясо бессмертных моллюсков Protostomia" main
    #2 : "61c0c5a71d1f82001bdaaa70" "Говяжий метеорит (отбивная)" main
    #3 : "61c0c5a71d1f82001bdaaa71" "Биокотлета из марсианской Магнолии" main ddd
    #4 : "61c0c5a71d1f82001bdaaa72" "Соус Spicy-X" sauce
    #5 : "61c0c5a71d1f82001bdaaa6e" "Филе Люминесцентного тетраодонтимформа" main
    #6 : "61c0c5a71d1f82001bdaaa73" "Соус фирменный Space Sauce" sauce ddd
    #7 : "61c0c5a71d1f82001bdaaa74" "Соус традиционный галактический" sauce
    #8 : "61c0c5a71d1f82001bdaaa6c" "Краторная булка N-200i" bun
    #9 : "61c0c5a71d1f82001bdaaa75" "Соус с шипами Антарианского плоскоходца" sauce
    #10 : "61c0c5a71d1f82001bdaaa76" "Хрустящие минеральные кольца" main ddd
    #11 : "61c0c5a71d1f82001bdaaa77" "Плоды Фалленианского дерева" main
    #12 : "61c0c5a71d1f82001bdaaa78" "Кристаллы марсианских альфа-сахаридов"
    #13 : "61c0c5a71d1f82001bdaaa79" "Мини-салат Экзо-Плантаго" main
    #14 : "61c0c5a71d1f82001bdaaa7a" "Сыр с астероидной плесенью" main