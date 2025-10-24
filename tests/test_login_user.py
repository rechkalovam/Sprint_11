from methods.user_methods import UserMethods
import allure

@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Положительный кейс логина пользователя")
    def test_login_user_success(self,register_user):
        status, message = UserMethods().login_user(register_user)
        assert status == 201 and message["token"] is not None, f'Полученный код ответа: {status}, тело ответа: {message}'
