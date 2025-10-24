import requests
import allure
from requests.exceptions import JSONDecodeError
from urls import BASE_URL, USER_SIGNIN_URL, USER_SIGNUP_URL


class UserMethods:

    @allure.step('Регистрация пользователя')
    def register_user(self, data):
        response = requests.post(f'{BASE_URL}{USER_SIGNUP_URL}', data=data)
        try:
            return response.status_code, response.json()
        except JSONDecodeError:
            return response.status_code, response.text

    @allure.step('Авторизация пользователя')
    def login_user(self, data):
        response = requests.post(f'{BASE_URL}{USER_SIGNIN_URL}', data=data)
        try:
            return response.status_code, response.json()
        except JSONDecodeError:
            return response.status_code, response.text

