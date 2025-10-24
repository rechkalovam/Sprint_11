from methods.user_methods import UserMethods
from helpers import HelpersMethods
from payloads import REGISTER_USER_TWICE_ERROR_BODY
import allure

@allure.feature("Регистрация пользователя")
class TestCreateUser:

    @allure.title("Положительный кейс регистрации пользователя")
    def test_register_user_success(self):
        data = {
            "email": HelpersMethods.generate_user_data()["email"],
            "password": HelpersMethods.generate_user_data()["password"],
            "submitPassword": HelpersMethods.generate_user_data()["password"]
        }
        status, message = UserMethods().register_user(data)
        assert status == 201 and message["access_token"] is not None, f'Полученный код ответа: {status}, тело ответа: {message}'

    @allure.title("Попытка повторной регистрации пользователя")
    def test_register_user_twice_error(self, register_user):
        data = {
            "email": register_user["email"],
            "password": register_user["password"],
            "submitPassword": register_user["password"]
        }
        status, message = UserMethods().register_user(data)
        assert status == 400 and message == REGISTER_USER_TWICE_ERROR_BODY, f'Полученный код ответа: {status}, тело ответа: {message}'